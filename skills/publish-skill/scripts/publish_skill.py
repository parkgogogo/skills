#!/usr/bin/env python3
"""Publish a local Codex skill into a GitHub skills repository."""

from __future__ import annotations

import argparse
import fnmatch
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


IGNORE_NAMES = {
    ".DS_Store",
    ".git",
    "__pycache__",
}
IGNORE_PATTERNS = {
    "*.pyc",
    "*.pyo",
    "deepseek-writing-*",
}


def fail(message: str, code: int = 1) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(code)


def run(
    args: list[str],
    *,
    cwd: Path | None = None,
    check: bool = True,
    capture: bool = True,
) -> subprocess.CompletedProcess[str]:
    kwargs = {
        "cwd": str(cwd) if cwd else None,
        "text": True,
    }
    if capture:
        kwargs.update({"stdout": subprocess.PIPE, "stderr": subprocess.PIPE})

    proc = subprocess.run(args, **kwargs)
    if check and proc.returncode != 0:
        detail = ""
        if capture:
            detail = (proc.stderr or proc.stdout or "").strip()
        fail(f"Command failed: {' '.join(args)}\n{detail}".rstrip())
    return proc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Publish a local Codex skill to GitHub under skills/<skill-name>/."
    )
    parser.add_argument("skill", help="Skill name or path.")
    parser.add_argument(
        "--repo",
        default="skills",
        help="Target repo name or owner/name. Defaults to skills under the current gh user.",
    )
    visibility = parser.add_mutually_exclusive_group()
    visibility.add_argument("--private", action="store_true", help="Create repo as private if missing.")
    visibility.add_argument("--public", action="store_true", help="Create repo as public if missing.")
    parser.add_argument("--message", default=None, help="Commit message.")
    parser.add_argument(
        "--keep-checkout",
        action="store_true",
        help="Keep the temporary checkout and print its path.",
    )
    return parser.parse_args()


def skill_roots() -> list[Path]:
    roots: list[Path] = []
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        roots.append(Path(codex_home).expanduser() / "skills")
    roots.extend(
        [
            Path("~/.codex/skills").expanduser(),
            Path("~/.agents/skills").expanduser(),
        ]
    )
    return roots


def resolve_skill(value: str) -> Path:
    candidate = Path(value).expanduser()
    if candidate.exists():
        return candidate.resolve()

    for root in skill_roots():
        candidate = root / value
        if candidate.exists():
            return candidate.resolve()

    fail(f"Skill not found: {value}")


def read_skill_name(skill_dir: Path) -> str:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        fail(f"Not a skill directory, missing SKILL.md: {skill_dir}")

    in_frontmatter = False
    for raw_line in skill_md.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line == "---":
            if not in_frontmatter:
                in_frontmatter = True
                continue
            break
        if in_frontmatter and line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip("\"'")
            if name:
                return name

    return skill_dir.name


def ensure_gh_auth() -> None:
    run(["gh", "auth", "status"], check=True)


def current_owner() -> str:
    proc = run(["gh", "api", "user", "--jq", ".login"], check=True)
    return proc.stdout.strip()


def repo_full_name(repo: str) -> str:
    if "/" in repo:
        return repo
    return f"{current_owner()}/{repo}"


def repo_exists(full_name: str) -> bool:
    proc = run(["gh", "repo", "view", full_name], check=False)
    return proc.returncode == 0


def ensure_repo(full_name: str, *, private: bool) -> None:
    if repo_exists(full_name):
        return

    visibility_flag = "--private" if private else "--public"
    run(
        [
            "gh",
            "repo",
            "create",
            full_name,
            visibility_flag,
            "--description",
            "Personal Codex skills",
        ],
        check=True,
    )


def ignore_names(_: str, names: list[str]) -> set[str]:
    ignored: set[str] = set()
    for name in names:
        if name in IGNORE_NAMES:
            ignored.add(name)
            continue
        if any(fnmatch.fnmatch(name, pattern) for pattern in IGNORE_PATTERNS):
            ignored.add(name)
    return ignored


def copy_skill(source: Path, checkout: Path, skill_name: str) -> Path:
    target = checkout / "skills" / skill_name
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, ignore=ignore_names)
    return target


def prepare_checkout(repo: str, temp_root: Path) -> Path:
    checkout = temp_root / "checkout"
    run(["gh", "repo", "clone", repo, str(checkout)], check=True)
    if not (checkout / ".git").exists():
        fail(f"Clone did not produce a git checkout: {checkout}")
    run(["git", "checkout", "-B", "main"], cwd=checkout, check=True)
    return checkout


def ensure_repo_basics(checkout: Path) -> None:
    readme = checkout / "README.md"
    if not readme.exists():
        readme.write_text(
            "# Skills\n\nPersonal Codex skills.\n\nSkills live under `skills/<skill-name>/`.\n",
            encoding="utf-8",
        )

    gitignore = checkout / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text("__pycache__/\n*.pyc\n.DS_Store\n", encoding="utf-8")


def has_changes(checkout: Path) -> bool:
    proc = run(["git", "status", "--porcelain"], cwd=checkout, check=True)
    return bool(proc.stdout.strip())


def publish(args: argparse.Namespace) -> None:
    ensure_gh_auth()

    source = resolve_skill(args.skill)
    skill_name = read_skill_name(source)
    full_repo = repo_full_name(args.repo)
    private = bool(args.private)
    if not args.private and not args.public:
        private = False

    ensure_repo(full_repo, private=private)

    temp_ctx = tempfile.TemporaryDirectory(prefix="publish-skill-")
    temp_root = Path(temp_ctx.name)
    try:
        checkout = prepare_checkout(full_repo, temp_root)
        ensure_repo_basics(checkout)
        target = copy_skill(source, checkout, skill_name)

        run(["git", "add", "README.md", ".gitignore", f"skills/{skill_name}"], cwd=checkout)
        if not has_changes(checkout):
            print(f"No changes to publish: https://github.com/{full_repo}/tree/main/skills/{skill_name}")
            return

        message = args.message or f"Publish {skill_name} skill"
        run(["git", "commit", "-m", message], cwd=checkout, check=True)
        run(["git", "push", "-u", "origin", "HEAD:main"], cwd=checkout, check=True)

        print(f"Published {target}")
        print(f"https://github.com/{full_repo}/tree/main/skills/{skill_name}")
    finally:
        if args.keep_checkout:
            print(f"Checkout kept at {temp_root}")
        else:
            temp_ctx.cleanup()


def main() -> int:
    publish(parse_args())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
