# Writing Shape Router

Use this before creating `writing_contract.md`. The router does not decide whether to write. It decides what the current material is fit to become.

The router is a hard shape-matching step: do not route weak or loose material into a high-commitment article just because the user asked for "an article". Briefs, summaries, notes, memos, short comments, reports, essays, profiles, and deep arguments are all valid writing outputs.

## Core Rule

Match the output shape to the material strength.

- If the material only supports facts and uncertainty, recommend a brief, source digest, research summary, or memo.
- If the material supports one narrow judgment, recommend a short comment, observation note, or narrow technical discussion.
- If the material supports a strong thesis with evidence, tension, counterexamples, and stakes, recommend a deeper essay, argument, investigation, profile, or long-form narrative.

If the user insists on a higher-commitment shape than the material supports, continue only with an explicit downgrade in `writing_contract.md`: narrow scope, weak conclusion strength, and no trend-level claim.

## Router Inputs

Before recommending a shape, inspect:

- Source of truth: user experience, interview, external sources, supplied draft, notes, codebase, data, or mixed material.
- Concrete material: scenes, process, artifacts, timestamps, decisions, failures, examples, data, quotes, comments, or documents.
- Tension: conflict, tradeoff, surprise, contradiction, cost, unresolved question, or changed mind.
- Reader job: what the reader needs to learn, decide, feel, remember, or do.
- Evidence strength: how direct the evidence is, whether it is verified, whether it supports a narrow or broad claim.
- Missing material: what would be needed to upgrade the shape.

## Recommendation Format

For research-heavy, external-source, news, or ambiguous writing tasks, produce 1-3 recommendations before calling DeepSeek. Show them to the user when confirmation is still needed; if the user has delegated the decision, record the recommendation in `writing_contract.md` and continue:

```md
## Writing Shape Router

Recommended shape: <shape>
Commitment level: low | medium | high
Why this fits: <material-based reason>
Conclusion strength: <what can be claimed safely>
Narrative engine: <engine from article-engines.md, if useful>
Needs more material to upgrade: <specific missing material>
Not suitable for: <shapes that would overclaim or mismatch the material>
```

The user does not need to know genre terminology. Recommend in plain language: "This is best as a technical retrospective", "This is only strong enough for a research brief", "This can become a work experience essay if we collect concrete scenes."

## Commitment Levels

These are not fixed genres. They are safeguards against overpromising.

### Low Commitment

Use when material is mostly external facts, early research, loose notes, or many sources without a real shared mechanism.

Likely shapes:

- News brief
- Source digest
- Research summary
- Work-status summary
- Reading note
- Observation note
- Tentative memo

Allowed behavior: organize, clarify, compare, preserve uncertainty.

Avoid: strong thesis, trend claim, moral conclusion, deep personal voice, invented connective tissue.

### Medium Commitment

Use when there is a specific problem, experience, dispute, mechanism, or practical lesson, but not enough evidence for a broad conclusion.

Likely shapes:

- Technical explanation
- Technical discussion
- Short comment
- Work experience sharing
- Project update
- Technical retrospective
- Narrow opinion piece
- Practical guide

Allowed behavior: make a focused judgment, explain cause/effect within the known boundary, show tradeoffs.

Avoid: industry-wide conclusions, sweeping claims, biography/profile tone without interview material.

### High Commitment

Use only when the material has enough depth, tension, evidence, and reader stakes.

Likely shapes:

- Deep technical essay
- Strong argument / op-ed
- Investigation
- Profile / biography
- Long-form retrospective
- Personal essay
- White paper / position paper
- Literary essay

Allowed behavior: strong thesis, extended structure, counterargument, layered evidence, scenes, emotional or rhetorical arc.

Required: enough source material to sustain the shape without abstraction-padding.

## Scene Packages

Use scene packages to converge open-ended writing requests. A package is not a fixed genre; it is a practical writing situation with expected material and suitable engines.

### Work Experience Sharing

Use when the user wants to share work, process, practice, or a change in how they operate.

Needs:

- Before/after workflow
- Concrete task or project
- What was hard, surprising, or costly
- Decisions made and why
- Results and remaining doubts

Good engines: lived workflow shift, hands-on failure retrospective, technical explainer from a problem.

Do not write as a big industry trend unless there is external evidence beyond the user's experience.

### Work Summary Or Internal Update

Use when the goal is to communicate completed work, current state, decisions, risks, or next steps to a team.

Needs:

- Objective
- What changed
- Evidence of completion
- Impact
- Risks/blockers
- Next actions

Good shapes: work summary, project update, decision memo, release note.

Do not over-style. Clarity and scanability matter more than literary voice.

### Technical Retrospective

Use when the material is a technical problem, incident, migration, performance issue, architecture decision, or tool adoption.

Needs:

- Initial problem
- Timeline or investigation path
- Failed attempts and turning points
- Technical mechanism
- Tradeoffs
- Outcome and remaining risk

Good engines: technical explainer from a problem, hands-on failure retrospective, experiment/data rebuttal.

### Technical Opinion Or Discussion

Use when there is a disputed practice, design choice, tool, standard, or engineering value.

Needs:

- Specific target of disagreement
- Why the common framing is wrong or incomplete
- Concrete examples
- Counterarguments
- Replacement principle or narrower rule

Good engines: engineering principle essay, experiment/data rebuttal.

Do not write this if the "opponent" is vague.

### Information Or Research Brief

Use when there are multiple sources but no strong shared mechanism or no strong authorial judgment yet.

Needs:

- Source list
- Key facts
- What is known vs uncertain
- Why the reader may care
- Suggested next research

Good shapes: news brief, source digest, research summary.

Do not force a narrative engine. The correct output may be structured clarity rather than an essay.

### Trend Or Phenomenon Commentary

Use only when multiple materials share a real mechanism, not just a loose theme.

Needs:

- Shared mechanism across sources
- At least one counterexample or boundary
- Concrete stakes
- Evidence that supports the scope of the claim
- A reason the reader needs the synthesis rather than the individual links

Good engines: short observation/conceptual metaphor, investigative critique, engineering principle essay.

Strict rule: if the connection between sources disappears when the umbrella concept is removed, route to an information brief instead.

### Biography, Profile, Or Personal Story

Use when writing about a person, founder, team, career, personal transformation, or life story.

Needs:

- Timeline
- 2-3 concrete scenes
- Other voices or external accounts when possible
- Stakes and contradictions
- Privacy boundaries
- Desired reader effect

Good engine: biography/profile reconstruction, artifact-driven personal history, lived workflow shift.

If the user wants a high-quality profile, gather more interview material before writing.

### Literary Essay Or Personal Essay

Use when the output should be expressive, reflective, or literary.

Needs:

- Personal experience or strong observational material
- Scene or object anchor
- Emotional or intellectual movement
- Language target
- What should remain unresolved

Do not create literary texture from external facts alone. If the material is only external sources, route to commentary or brief instead.

## Over-Conceptualization Checks

Before recommending a high-commitment commentary or essay, answer:

- Can the article state its problem without a vague umbrella concept?
- Does each source contribute a different pressure point, or are they just examples pasted under the same label?
- Is there a concrete reader benefit beyond "notice this pattern"?
- Would the piece still matter if one source were removed?
- Is the scope narrow enough for the evidence?
- Is there a better low-commitment shape that would be more honest?

If these fail, do not recommend deep commentary. Recommend a brief, source digest, or narrower short comment.
