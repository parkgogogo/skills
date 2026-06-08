---
name: deepseek-writing
description: Use when Codex needs to write, draft, rewrite, or finalize long-form prose such as articles, essays, blog posts, columns, newsletters, speeches, or opinion pieces with DeepSeek as the final writing engine. Trigger for writing tasks where Codex must grill the user for intent, externalize context into files, call the DeepSeek API, review quality, and only request DeepSeek rewrites after explicit author/user confirmation, without Codex editing the final article text.
---

# DeepSeek Writing

Use this skill to make DeepSeek the final author for long-form prose. Codex owns the pre-writing process, context preparation, fact gathering, brief confirmation loop, and review loop. DeepSeek owns the writing brief and every final article draft.

## Non-Negotiables

- Run enough pre-writing grill to remove material ambiguity. Do not assume the user gave enough intent in the first message, but do not ask questions only to fill a template.
- Do not collapse the grill into private assumptions. User-facing writing intent and style must be confirmed by the user unless they explicitly delegate those choices to Codex with wording such as "you decide", "use your recommendation", "follow the process", or equivalent.
- If research or source collection is needed, run a post-research shape check before writing the contract. Show or record the discovered material's likely output shapes and style options. If the user has already delegated the decision, proceed with Codex's recommendation and record that delegation in `writing_contract.md`; otherwise wait for confirmation.
- Do not call DeepSeek until a `writing_contract.md` exists.
- Do not call DeepSeek for the final article until DeepSeek has produced a `deepseek_brief.md` and the author/user has confirmed it or explicitly delegated approval.
- Do not let DeepSeek invent facts. Facts must come from user-provided material, local files Codex has read, or web/source research Codex has performed.
- Do not route weak or loose material into a high-commitment article. Use the writing shape router to recommend the right output shape before drafting.
- Do not edit the final article text yourself. If a draft is flawed, write review notes and show the flaw to the author/user. Do not ask DeepSeek to rewrite until the author/user explicitly confirms that rewrite.
- Never run an automatic rewrite after review. Every rewrite, including typo-only, style, factual, AI-smell, and style-contamination rewrites, requires explicit author/user confirmation after the review notes are available.
- Ban the binary contrast construction `不是 X，而是 Y` and close variants such as `不是...而是...`, `not X but Y`, and `not X; rather Y`. If an exclusion is necessary, state it plainly in one sentence and make the affirmative point in a separate sentence.
- Keep intermediate context in a temporary directory by default. After success, preserve only the final article unless the user explicitly asks to keep inputs.
- Default final article language is Chinese unless the writing contract says otherwise.
- Default model is `deepseek-v4-pro` with thinking enabled and `reasoning_effort=high`.

## Workflow

1. Grill the writing intent.

Ask focused questions until the contract can be written. Ask one question at a time when the missing decision is important. Provide a recommended answer with each question. If the user delegates the decision, choose conservatively and keep moving.

Start by classifying the writing task. Read `references/writing-shape-router.md` and `references/article-engines.md` when the task involves an article, essay, profile, biography, personal story, technical narrative, work summary, news/source synthesis, or a complaint about AI smell. Identify the source of truth, recommend a writing shape, and choose one primary article engine before writing the contract.

Separate factual discovery from expressive intent:

- Facts, examples, timelines, source coverage, and technical details may be discovered by reading the codebase, local notes, supplied files, public sources, APIs, CLI tools, browser output, or connectors.
- Expressive choices must not be inferred silently. Ask the user about the intended thesis, reader effect, stance, article type, voice, style exclusions, and length only when those choices are material and not already delegated. If delegated, choose the lowest-claim shape that fits the material and record the choice.
- For personal, interview-based, biography, founder-story, memoir-like, or first-person experience writing, use the deep grill in `references/article-engines.md`. Collect chronology, concrete scenes, other voices, stakes, contradictions, privacy boundaries, and reader effect before calling DeepSeek. Do not accept only abstract conclusions unless the user explicitly wants a short abstract statement.
- For external-material synthesis, such as news/source roundups, do not force a personal-experience grill. Confirm or infer scope and source boundaries, gather material, then use the post-research shape check to choose the angle, writing shape, article engine, stance strength, and conclusion strength.
- If the user does not know what kind of writing they need, do not ask them to name a genre. Use `references/writing-shape-router.md` to recommend 1-3 suitable shapes in plain language.

For research-heavy writing, use two checkpoints:

- **Initial checkpoint**: confirm the research scope, time window, source boundary, and rough deliverable before gathering material unless the user already supplied or delegated them.
- **Post-research shape check**: after collecting material, run the writing shape router. Summarize or record 1-3 viable output shapes, including low-commitment options such as brief, source digest, or research summary when appropriate. For each option, state why it fits, conclusion strength, missing material needed to upgrade, and what shape would overclaim. Include Codex's recommendation. Ask the user to confirm only if they have not delegated the decision or if the recommendation conflicts with their stated goal.

Use whatever collection method fits the task: local file reads, codebase inspection, user-provided files, web browsing, APIs, CLI tools, browser automation, MCP connectors, or domain-specific skills. This skill governs the writing workflow, not the research transport.

If the task involves time-sensitive facts, news, policy, product versions, public figures, prices, or precise citations, research first and record sources in `source_context.md`; then run the post-research shape check before drafting.

2. Create a temporary writing bundle.

Use a temporary directory unless the user requests a specific workdir. Create these files:

- `writing_contract.md`
- `source_context.md`
- `prompt_set.md`
- `deepseek_brief.md`
- `confirmed_brief.md`
- Optional extra context files, such as transcripts, notes, outlines, or excerpts

For long-form articles, essays, blog posts, technical narratives, work summaries, or any task where the user complains about AI smell, read `references/writing-shape-router.md` and `references/article-engines.md` before creating `prompt_set.md`. Select the writing shape first, then the article engine.

The `writing_contract.md` should be as small as the task allows. Minimum required fields:

- Reader job: what this piece should help the reader understand, decide, feel, or do
- Article type / expected shape
- Source-of-truth mode, source boundaries, and usable facts
- Writing shape router recommendation, commitment level, and conclusion strength
- User-confirmed decisions or explicit delegation
- Things DeepSeek must not invent
- Language, length, and format
- Success and failure criteria

Add expanded fields only when they matter: target reader, desired reader change, primary article engine, rejected shapes, core judgment/thesis/stance, tone and style exclusions, privacy boundaries, assumptions, or other constraints. Do not use assumptions for the core thesis, reader effect, or style unless the user explicitly delegated those choices. If a missing field would change the piece materially, keep grilling; otherwise record a conservative default and proceed.

Keep Codex-authored context de-styled so DeepSeek does not inherit Codex's prose habits:

- `source_context.md` must be a structured evidence packet, not a prewritten article or narrative memo. Prefer fields, bullets, tables, and labels over explanatory paragraphs.
- `writing_contract.md` should be semi-structured and concise. Do not write it like an article introduction, editorial note, or sample opening.
- `prompt_set.md` may contain instructions, but must not contain polished sample paragraphs, rhetorical templates, or attractive prose that DeepSeek could imitate.
- Avoid using Codex's own turns of phrase as connective tissue in any context file. The context files are facts and constraints, not style samples.

The `source_context.md` must list only facts that DeepSeek may use. Include source links, local file paths, or "user-provided" labels when available. If facts are insufficient to support the core judgment, keep grilling or gather more sources before calling DeepSeek.

For external-source tasks, structure `source_context.md` as item records where possible:

```md
## Item: <title or artifact>

- Source:
- Source type:
- Facts:
  - ...
- Public discussion signals, if any:
  - ...
- Safe claims:
  - ...
- Unsafe claims:
  - ...
- Relevance to reader:
  - ...
```

The `prompt_set.md` is task-specific. It should translate the contract into writing instructions for this article only. Do not hard-code reusable writing theory there when `references/base_writing_prompt.md` already covers the baseline.

If the material is routed to a low-commitment shape such as brief, source digest, research summary, work update, or memo, the prompt set must prioritize clarity, source boundaries, uncertainty, and reader utility over literary prose or a strong thesis.

3. Ask DeepSeek for a writing brief.

The brief is a planning artifact, not the final article. It should decide the article's shape, order, emphasis, omissions, source usage, and ending behavior. It should not be polished prose.

Use the bundled script:

```bash
python3 /Users/gongyuan/.codex/skills/deepseek-writing/scripts/deepseek_write.py \
  --task brief \
  --contract /tmp/deepseek-writing-xxxx/writing_contract.md \
  --context /tmp/deepseek-writing-xxxx/source_context.md \
  --prompt-set /tmp/deepseek-writing-xxxx/prompt_set.md \
  --output /tmp/deepseek-writing-xxxx/deepseek_brief.md
```

Show `deepseek_brief.md` to the author/user and ask for confirmation or changes. Do not call DeepSeek for the final article until this step is resolved. Codex may point out obvious brief risks, but should not silently rewrite the brief into Codex's voice.

If the author/user approves the brief unchanged, copy it to `confirmed_brief.md`. If the author/user gives small changes, record them in `confirmed_brief.md` as user-confirmed structured notes appended to the DeepSeek brief. If the requested changes materially alter the article's shape, stance, or source usage, ask DeepSeek for a new brief and confirm again.

4. Call DeepSeek for the final article.

Default context rule: include the confirmed brief and a structured source context. The brief controls the writing route; the source context remains the fact boundary. To reduce context pollution, create `final_source_context.md` by copying or trimming `source_context.md` down to only the facts and boundaries needed by the confirmed brief. Do not omit source context unless the confirmed brief itself contains every fact, source boundary, and safe/unsafe claim needed for the article.

Use the bundled script:

```bash
python3 /Users/gongyuan/.codex/skills/deepseek-writing/scripts/deepseek_write.py \
  --task article \
  --contract /tmp/deepseek-writing-xxxx/writing_contract.md \
  --context /tmp/deepseek-writing-xxxx/final_source_context.md \
  --prompt-set /tmp/deepseek-writing-xxxx/prompt_set.md \
  --extra-context /tmp/deepseek-writing-xxxx/confirmed_brief.md \
  --output ./deepseek_article.md
```

Add repeated `--extra-context` arguments for additional files.

For rewrites:

```bash
python3 /Users/gongyuan/.codex/skills/deepseek-writing/scripts/deepseek_write.py \
  --task article \
  --contract /tmp/deepseek-writing-xxxx/writing_contract.md \
  --context /tmp/deepseek-writing-xxxx/final_source_context.md \
  --prompt-set /tmp/deepseek-writing-xxxx/prompt_set.md \
  --extra-context /tmp/deepseek-writing-xxxx/confirmed_brief.md \
  --rewrite-from /tmp/deepseek-writing-xxxx/draft_v1.md \
  --review /tmp/deepseek-writing-xxxx/review_v1.md \
  --rewrite-confirmed \
  --output ./deepseek_article.md
```

Use `--rewrite-confirmed` only after the author/user has explicitly approved that specific rewrite. The script rejects rewrite mode without it.

The script reads `DEEPSEEK_API_KEY` from the environment. It exits without writing an article if the key is missing.

5. Review, then ask for rewrite approval if needed.

Codex must review the DeepSeek draft against the contract, source context, prompt set, and the anti-AI-smell rubric below. Codex must not directly repair wording, title, punctuation, paragraph order, or final article text.

If the draft fails for reasons other than style contamination, create `review_vN.md` with precise rewrite instructions, show the author/user the reason for the proposed rewrite, and wait for explicit confirmation. Only after confirmation may Codex call the script again with `--rewrite-from`, `--review`, and `--rewrite-confirmed`. DeepSeek must output a complete replacement article, not a patch.

If the failure is style contamination from Codex-authored context, use a fresh rewrite instead of normal rewrite:

- Do not pass the contaminated previous draft with `--rewrite-from`.
- Create review notes that summarize the contamination pattern without quoting large parts of the contaminated draft.
- Show the author/user the contamination finding and wait for explicit confirmation before any fresh rewrite.
- Re-call the script as a new generation from the contract, source context, prompt set, and review notes supplied as extra context or incorporated into the prompt set only after confirmation.
- Preserve the same facts and contract; only remove the contaminated draft as a style anchor.

For rewrite iterations, update this skill or its bundled prompt references only when the failure pattern is reusable beyond the current article, has repeated across tasks or drafts, or the user explicitly asks to preserve the lesson. Otherwise keep the fix in `review_vN.md`. Do not turn one-off draft defects into permanent scenario rules.

There is no automatic rewrite limit because there are no automatic rewrites. After each draft review, stop and ask for confirmation before another rewrite. If repeated confirmed rewrites still fail, explain the remaining issues and recommend stopping or changing the contract.

6. Clean up.

By default, delete the temporary bundle after the final article is produced and reviewed. Preserve only the final article file. Do not create metadata files or raw response JSON unless the user explicitly asks for debug artifacts.

## Script Defaults

- API key: `DEEPSEEK_API_KEY` is required.
- Base URL: `DEEPSEEK_BASE_URL` or `https://api.deepseek.com`.
- Model: CLI `--model`, then `DEEPSEEK_MODEL`, then `deepseek-v4-pro`.
- Thinking: `enabled`.
- Reasoning effort: `high`.
- Output: current directory as `deepseek_<task>_YYYYMMDD_HHMMSS.md` unless `--output` is provided.
- Retries: network errors, timeouts, HTTP 429, and HTTP 5xx retry up to two times; HTTP 4xx auth/request errors fail directly.

## Quality Review

Check the draft for:

- It satisfies the writing contract.
- The writing shape matches the material strength. It does not turn a brief-worthy source bundle into a fake deep essay.
- The reader job or central purpose is clear. For medium/high-commitment articles, the thesis is clear and specific.
- The reader can tell why the piece exists.
- All factual claims are supported by `source_context.md`.
- The article does not expose process notes, prompt boundaries, or apologies.
- It obeys language, length, format, and reference requirements.
- It avoids the style exclusions named in the contract.
- It does not use the binary contrast construction `不是 X，而是 Y` or close variants such as `不是...而是...`, `not X but Y`, or `not X; rather Y`.
- For daily briefs, source digests, or research summaries, source labels, platform names, product names, and links are part of reader utility. Reject drafts that mistype source labels such as HN/Hacker News, tell the reader to open or read a source without providing a usable link when links are required, or harden discussion signals into established facts.
- It does not show obvious style contamination from Codex-authored context. Reject drafts that read like the contract, source context, or prompt set were used as prose models rather than evidence and constraints.

If any item fails, report the issue and ask the author/user whether to rewrite. Do not fix the article yourself and do not request a DeepSeek rewrite until confirmation.

## Anti-AI-Smell Review

Reject the draft and ask the author/user whether to rewrite if it has obvious model prose traits:

- The central concept is repeated mechanically in most paragraphs.
- Paragraphs follow the same formula: topic summary, abstract interpretation, thesis callback.
- The article overuses symmetrical transitions such as "同样", "再往上", "最后", "本质上", "这说明".
- The article uses the paired contrast formula `不是 X，而是 Y`, especially as a thesis sentence, section transition, or ending turn.
- Every source item is domesticated into a neat proof point; no friction, surprise, doubt, or observed mess remains.
- The prose relies on concept nouns instead of concrete scenes, human stakes, or specific moments from the material.
- The authorial presence is absent: no felt judgment, hesitation, irritation, irony, or concrete reason the piece matters.
- The ending performs generic elevation instead of landing on a precise, earned observation.
- The article over-conceptualizes weakly related sources into a trend, phenomenon, or grand claim.

## Style Contamination Review

Check for obvious contamination from Codex-authored context. This is not the same as generic AI smell: a draft can be fluent and factually correct while still sounding like the preparatory notes.

Reject the draft and ask the author/user whether to rewrite if:

- It reads like `source_context.md`, `writing_contract.md`, or `prompt_set.md` was rewritten into prose.
- It preserves the same paragraph order, transition rhythm, or analytical voice as the context packet when the final article should have its own movement.
- It turns Codex's preparatory judgments into the article's voice without transformation.
- It sounds like a materials curator explaining the bundle instead of a final author writing for the reader.

Do not rely only on enumerating Codex catchphrases; the problem is structural imitation, not a fixed list of phrases. The paired contrast construction `不是 X，而是 Y` is a special hard ban because it spreads as a reusable rhetorical template. Codex's self-audit is imperfect, so treat this check as a coarse gate for obvious contamination. If triggered and the author/user confirms a rewrite, use a fresh rewrite: do not feed the contaminated draft back as `previous_draft`.

When preparing rewrite notes for AI smell after author/user confirmation:

- Prefer fewer source threads treated more deeply over covering every collected item.
- Ask for uneven paragraph lengths and varied sentence rhythms.
- Ask for one or two concrete scenes or comment-thread moments to carry the argument.
- Ask DeepSeek to use the core thesis sparingly; do not repeat the same thesis phrase in every paragraph.
- Allow controlled imperfection: a small aside, a sharper sentence, or a restrained ironic turn is better than perfectly smooth memo prose.
- Keep factual claims within `source_context.md`; "human" does not mean inventing anecdotes.
- Do not trade model-smoothness for unsupported dramatization. Colloquial, sharper, or more human phrasing must still preserve the exact source boundary.
- Watch for claim creep during humanizing rewrites: "input to another AI step" must not become "training data"; "commenter speculation" must not become established fact.
- Preserve attribution strength. If `source_context.md` says "commenters said", "some noted", "discussion treated as", or "not independently verified", the article must present it as discussion context, not as established fact.
- Avoid unprovided scale inflation. Do not add phrases like "millions of users", "countless accounts", "everyone", or other quantity-like claims unless the source context provides that scale.
- If a draft is too long, ask for structural compression, not just sentence-level trimming. Remove one supporting thread or merge two adjacent movements before asking for another rewrite.
