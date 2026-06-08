#!/usr/bin/env python3
"""Call DeepSeek to produce a writing brief or final article from prepared context files."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path


DEFAULT_BASE_URL = "https://api.deepseek.com"
DEFAULT_MODEL = "deepseek-v4-pro"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a writing brief or final article with DeepSeek from prepared context files."
    )
    parser.add_argument(
        "--task",
        choices=("brief", "article"),
        default="article",
        help="Artifact to generate. Use brief before author/user confirmation, article for final prose.",
    )
    parser.add_argument("--contract", required=True, help="Path to writing_contract.md.")
    parser.add_argument("--context", required=True, help="Path to source_context.md.")
    parser.add_argument("--prompt-set", required=True, help="Path to task-specific prompt_set.md.")
    parser.add_argument(
        "--base-prompt",
        default=None,
        help="Path to base_writing_prompt.md. Defaults to this skill's bundled reference.",
    )
    parser.add_argument(
        "--extra-context",
        action="append",
        default=[],
        help="Additional context file. May be passed more than once.",
    )
    parser.add_argument("--rewrite-from", default=None, help="Previous draft to rewrite.")
    parser.add_argument("--review", default=None, help="Review notes for rewrite mode.")
    parser.add_argument(
        "--rewrite-confirmed",
        action="store_true",
        help="Required in rewrite mode after explicit author/user confirmation.",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output path. Defaults to ./deepseek_<task>_YYYYMMDD_HHMMSS.md.",
    )
    parser.add_argument(
        "--model",
        default=os.environ.get("DEEPSEEK_MODEL", DEFAULT_MODEL),
        help="DeepSeek model. Defaults to DEEPSEEK_MODEL or deepseek-v4-pro.",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("DEEPSEEK_BASE_URL", DEFAULT_BASE_URL),
        help="DeepSeek OpenAI-compatible base URL.",
    )
    parser.add_argument(
        "--thinking",
        choices=("enabled", "disabled"),
        default="enabled",
        help="DeepSeek thinking mode.",
    )
    parser.add_argument(
        "--reasoning-effort",
        choices=("high", "max"),
        default="high",
        help="DeepSeek reasoning effort.",
    )
    parser.add_argument("--max-tokens", type=int, default=None, help="Optional max output tokens.")
    parser.add_argument("--timeout", type=float, default=180.0, help="HTTP timeout in seconds.")
    parser.add_argument(
        "--retries",
        type=int,
        default=2,
        help="Retries for network errors, 429, and 5xx responses.",
    )
    return parser.parse_args()


def fail(message: str, exit_code: int = 1) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(exit_code)


def read_text(path_value: str, label: str) -> str:
    path = Path(path_value).expanduser()
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(f"{label} file not found: {path}")
    except OSError as exc:
        fail(f"Could not read {label} file {path}: {exc}")

    if not text.strip():
        fail(f"{label} file is empty: {path}")
    return text


def default_base_prompt_path() -> Path:
    return Path(__file__).resolve().parents[1] / "references" / "base_writing_prompt.md"


def wrap_section(name: str, content: str, attrs: str = "") -> str:
    attr_text = f" {attrs}" if attrs else ""
    return f"<{name}{attr_text}>\n{content.strip()}\n</{name}>"


def build_user_message(args: argparse.Namespace) -> str:
    parts = [
        wrap_section("writing_contract", read_text(args.contract, "contract")),
        wrap_section("source_context", read_text(args.context, "context")),
        wrap_section("prompt_set", read_text(args.prompt_set, "prompt set")),
    ]

    for index, extra_path in enumerate(args.extra_context, start=1):
        display_name = Path(extra_path).name
        content = read_text(extra_path, f"extra context #{index}")
        parts.append(wrap_section("extra_context", content, f'name="{display_name}"'))

    if bool(args.rewrite_from) != bool(args.review):
        fail("--rewrite-from and --review must be provided together.")

    if args.rewrite_from and args.review:
        if args.task != "article":
            fail("Rewrite mode is only supported for --task article.")
        if not args.rewrite_confirmed:
            fail(
                "Rewrite mode requires --rewrite-confirmed after explicit author/user confirmation."
            )
        parts.append(wrap_section("previous_draft", read_text(args.rewrite_from, "previous draft")))
        parts.append(wrap_section("review_notes", read_text(args.review, "review notes")))
        instruction = (
            "Rewrite the article as a complete replacement draft. Output only the final article."
        )
    else:
        if args.task == "brief":
            instruction = (
                "Create the writing brief for author/user confirmation. "
                "This is not the final article. Output only the brief."
            )
        else:
            instruction = "Write the article. Output only the final article."

    parts.append(wrap_section("final_instruction", instruction))
    return "\n\n".join(parts)


def build_payload(args: argparse.Namespace, system_prompt: str, user_message: str) -> dict:
    payload = {
        "model": args.model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        "stream": False,
        "thinking": {"type": args.thinking},
        "reasoning_effort": args.reasoning_effort,
    }

    if args.max_tokens is not None:
        if args.max_tokens <= 0:
            fail("--max-tokens must be greater than 0.")
        payload["max_tokens"] = args.max_tokens

    return payload


def completion_url(base_url: str) -> str:
    return base_url.rstrip("/") + "/chat/completions"


def should_retry_status(status: int) -> bool:
    return status == 429 or 500 <= status <= 599


def parse_error_body(exc: urllib.error.HTTPError) -> str:
    try:
        body = exc.read().decode("utf-8", errors="replace")
    except OSError:
        body = ""
    return body.strip()


def post_json(url: str, api_key: str, payload: dict, timeout: float, retries: int) -> dict:
    encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }

    last_error = None
    for attempt in range(retries + 1):
        request = urllib.request.Request(url, data=encoded, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                response_body = response.read().decode("utf-8")
                return json.loads(response_body)
        except urllib.error.HTTPError as exc:
            body = parse_error_body(exc)
            if should_retry_status(exc.code) and attempt < retries:
                last_error = f"HTTP {exc.code}: {body}"
                time.sleep(min(2**attempt, 8))
                continue
            detail = f": {body}" if body else ""
            fail(f"DeepSeek API request failed with HTTP {exc.code}{detail}")
        except urllib.error.URLError as exc:
            last_error = str(exc.reason)
            if attempt < retries:
                time.sleep(min(2**attempt, 8))
                continue
            fail(f"DeepSeek API request failed: {last_error}")
        except TimeoutError as exc:
            last_error = str(exc)
            if attempt < retries:
                time.sleep(min(2**attempt, 8))
                continue
            fail(f"DeepSeek API request timed out: {last_error}")
        except json.JSONDecodeError as exc:
            fail(f"DeepSeek API returned invalid JSON: {exc}")

    fail(f"DeepSeek API request failed: {last_error or 'unknown error'}")


def extract_content(response_json: dict) -> str:
    try:
        choices = response_json["choices"]
        message = choices[0]["message"]
        content = message["content"]
    except (KeyError, IndexError, TypeError):
        fail("DeepSeek API response did not contain choices[0].message.content.")

    if not isinstance(content, str) or not content.strip():
        fail("DeepSeek API returned empty content.")

    return content.strip() + "\n"


def output_path(path_value: str | None, task: str) -> Path:
    if path_value:
        return Path(path_value).expanduser()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return Path.cwd() / f"deepseek_{task}_{timestamp}.md"


def write_output(path: Path, article: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.is_dir():
        fail(f"Output path is a directory: {path}")

    try:
        path.write_text(article, encoding="utf-8")
    except OSError as exc:
        fail(f"Could not write output file {path}: {exc}")


def main() -> int:
    args = parse_args()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        fail("DEEPSEEK_API_KEY is not set.\nSet it in your environment before running this script.")

    base_prompt_path = Path(args.base_prompt).expanduser() if args.base_prompt else default_base_prompt_path()
    system_prompt = read_text(str(base_prompt_path), "base prompt")
    user_message = build_user_message(args)
    payload = build_payload(args, system_prompt, user_message)

    response_json = post_json(
        completion_url(args.base_url),
        api_key=api_key,
        payload=payload,
        timeout=args.timeout,
        retries=args.retries,
    )
    content = extract_content(response_json)
    destination = output_path(args.output, args.task)
    write_output(destination, content)
    print(str(destination))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
