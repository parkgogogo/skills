# Article Engines And Grill Patterns

Use this reference with `writing-shape-router.md` before writing `writing_contract.md` for long-form prose. The shape router decides what the material is fit to become. This file then helps choose the narrative engine and grill depth.

## First Decision: Source Of Truth

Classify the task by where the article's living material comes from.

### Personal Or Interview-Based

Use when the article is meant to express the user's own experience, a subject's life, founder story, personal essay, speech, memoir-like post, profile, or biography.

Codex must run a deep grill. The first message is rarely enough.

Collect:

- Core claim the subject wants the reader to understand.
- Chronology: before, trigger, turning point, aftermath, current position.
- Concrete scenes: places, objects, tools, conversations, failures, costs, delays, awkward moments, surprises.
- Other voices: what colleagues, users, friends, critics, family, or teammates said. Mark whether these are direct quotes, paraphrases, or impressions.
- Stakes: what could have gone wrong, what was lost, what changed materially.
- Contradictions: places where the subject is unsure, embarrassed, still irritated, or has changed their mind.
- Boundaries: what must stay private, what names can be used, what should be anonymized, what cannot be asserted.
- Desired reader effect: admiration, trust, understanding, warning, recruitment, reflection, technical learning, or reputation repair.

Do not proceed if the bundle only contains abstract conclusions. Ask for at least 2-3 concrete scenes or artifacts unless the user explicitly wants a short abstract statement.

### External-Material Synthesis

Use when the article is built from public sources, public discussions, news, papers, release notes, docs, datasets, repos, or other material Codex gathers.

Codex should not ask the user for personal experience unless the desired article stance requires it. The grill is lighter and split into checkpoints:

- Initial checkpoint: scope, source boundary, time window, deliverable shape.
- Research pass: collect and classify material.
- Post-research shape check: present or record 2-3 viable article angles and 2-3 style/engine options. Ask the user to choose only when the choice is not already delegated or when Codex's recommendation conflicts with the user's stated goal.

The authorial stance can be editorial, analytical, skeptical, explanatory, or curatorial, but it must be grounded in the collected material. Do not fabricate first-person experience.

Concrete writing is still required, but concrete does not mean invented. Do not create a composite user, imagined opening scene, or representative anecdote unless the source bundle explicitly contains it.

### Supplied-Draft Rewrite

Use when the user provides an existing draft.

Codex should grill for intended reader, thesis, non-negotiable points, acceptable degree of structural change, and style exclusions. The user's initial rewrite request counts as confirmation for the first DeepSeek draft only; any subsequent rewrite after review requires explicit author/user confirmation. DeepSeek must perform the rewrite; Codex may review but not directly rewrite final prose.

### Argument From User Notes

Use when the user provides rough bullets, voice memos, transcripts, or scattered notes.

Treat the user as the source of truth. Grill for missing connective tissue, examples, and judgment. Convert the notes into a source context and a contract; do not silently invent missing evidence.

## Article Engines

Choose one primary engine. A secondary engine may be listed, but do not blend more than two unless the article is intentionally a magazine feature.

An engine is not a writing shape. A source digest, work memo, short comment, technical retrospective, or deep essay may use different engines depending on the material. Do not use an engine to justify a higher-commitment shape than the material can support.

### Lived Workflow Shift

Best when the article is about a person changing how they work.

Opening move: begin with past skepticism, an old workflow, or a failed prior attempt.

Progression: show the concrete new workflow, then what became easier, then what became socially or creatively awkward.

Ending: leave the reader with the new unresolved tradeoff, not a universal trend claim.

### Biography Or Profile Reconstruction

Best when writing a personal biography, founder profile, career story, or profile-like essay from interviews and third-party accounts.

Opening move: start with a scene, decision, object, failure, or contradiction that reveals the subject.

Progression: move between chronology and interpretation. Use other voices to complicate the subject's self-story.

Ending: land on what changed in the subject's life or what remains unresolved about them.

Grill requirement: collect chronology, 2-3 scenes, other voices, stakes, privacy boundaries, and the intended reader effect.

### Engineering Principle Essay

Best when the article argues for a standard, priority, or taste judgment.

Opening move: name the value hierarchy or the practice being challenged.

Progression: test the judgment against concrete situations. Show what the popular frame gets backward.

Ending: offer a replacement principle or a precise boundary.

### Technical Explainer From A Problem

Best when the article teaches a technical topic through a practical need.

Opening move: start with the problem that forced the explanation.

Progression: define the mechanism only when the reader needs it, then run through constraints, alternatives, and consequences.

Ending: narrow what the reader should now be able to judge or try.

### Experiment Or Data Rebuttal

Best when responding to a claim using measurements, tests, or structured evidence.

Opening move: reduce the dispute to a measurable question.

Progression: show results, then explain what the results do and do not prove.

Ending: keep the claim narrow. Underpowered evidence should stay underpowered.

### Investigative Critique

Best when public claims, company narratives, or technical systems need scrutiny.

Opening move: identify the mismatch between what is said and what the evidence shows.

Progression: document the evidence chain and preserve attribution strength.

Ending: land on the real implication or incentive, not a vague warning.

### Hands-On Failure Retrospective

Best when the article comes from trying something for long enough to become annoyed.

Opening move: explain why the setup originally looked attractive.

Progression: split solved and unsolved problems; let time, maintenance, and emotional cost accumulate.

Ending: explain the practical decision now, not the theoretical verdict forever.

### Community Ethics Or Governance

Best when writing about trust, responsibility, norms, or harm inside a community.

Opening move: use a concrete situation to expose the moral problem.

Progression: make the judgment, then show where the judgment is uncomfortable or self-implicating.

Ending: prefer a concrete norm or boundary over moral elevation.

### Short Observation Or Conceptual Metaphor

Best when one small concept can carry the article.

Opening move: name a recognizable behavior or oddity.

Progression: follow the metaphor only as far as it remains useful.

Ending: leave the reader with a concrete tell they can notice later.

### Artifact-Driven Personal History

Best when a personal memory is anchored by an old object, document, program, photo, or artifact.

Opening move: start with the artifact.

Progression: explain the old constraints and why the artifact mattered then.

Ending: keep the affection modest; do not pretend the old work was better than it was.

## External Discussion Or Link-Roundup Scenario

For tasks like "collect HN discussions from the last N hours and write an article" or "collect recent public discussions / links and turn them into writing":

1. Confirm or infer only the research scope: source sections or lists, time window, topic filters, and whether comments or linked articles matter.
2. Collect external material. Include title, URL, platform metadata if available, submission time if available, linked article summaries, and notable public-discussion tensions.
3. Run `writing-shape-router.md` first. Recommend the most honest output shape: source digest, research summary, short comment, technical discussion, phenomenon commentary, or another shape that fits the material.
4. Classify the material into possible engines. Common choices:
   - External-material synthesis with a curated editorial angle.
   - Technical explainer from a problem, if one technical topic dominates.
   - Investigative critique, if a public claim or incentive mismatch dominates.
   - Short observation, if the material reveals one compact social or technical behavior.
5. Run the post-research shape check before DeepSeek writes. Ask the user to confirm only when confirmation is still needed:
   - article angle
   - writing shape and commitment level
   - article engine
   - stance strength
   - length and format
   If the user has already delegated these decisions, record Codex's recommendation in the contract and continue.
6. Do not pretend Codex has first-hand experience of the events. The article can have a viewpoint, but its facts must come from collected material.

If the collected items only share a loose theme, route to a source digest or research summary. Do not invent a trend commentary by forcing unrelated items under an umbrella concept.
