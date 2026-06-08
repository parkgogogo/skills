---
name: publish-skill
description: Use when Codex needs to publish or sync a local Codex skill into a GitHub repository that stores skills under `skills/<skill-name>/`. Handles copying the skill directory, excluding caches, committing, and pushing through `gh`/git.
---

# Publish Skill

Use this skill to publish a local skill directory to a GitHub repository layout:

```text
skills/
  <skill-name>/
    SKILL.md
    ...
```

## Workflow

1. Identify the source skill.

Accept either a skill name, such as `deepseek-writing`, or an absolute/local path. If only a name is given, resolve it from:

- `$CODEX_HOME/skills`
- `~/.codex/skills`
- `~/.agents/skills`

Do not publish a directory that lacks `SKILL.md`.

2. Identify the target repository.

Default repo name is `skills` under the current authenticated GitHub user. A full `owner/name` repo may also be supplied.

Publishing requires a valid `gh` login. If `gh auth status` fails, stop and ask the user to re-authenticate; do not try to upload through another account silently.

3. Run the bundled script.

```bash
python3 /Users/gongyuan/.codex/skills/publish-skill/scripts/publish_skill.py deepseek-writing --repo skills
```

Useful options:

```bash
python3 /Users/gongyuan/.codex/skills/publish-skill/scripts/publish_skill.py /path/to/skill --repo owner/skills
python3 /Users/gongyuan/.codex/skills/publish-skill/scripts/publish_skill.py deepseek-writing --repo skills --private
python3 /Users/gongyuan/.codex/skills/publish-skill/scripts/publish_skill.py deepseek-writing --repo skills --message "Publish deepseek-writing"
```

The script:

- Creates the repository if it does not exist and `gh` has permission.
- Clones the repository to a temporary checkout.
- Copies the skill to `skills/<skill-name>/`.
- Excludes `__pycache__/`, `*.pyc`, `.DS_Store`, `.git/`, and temporary bundles.
- Commits only when there are changes.
- Pushes to the repository default branch, or `main` for a newly created empty repo.

4. Report the result.

Return the GitHub repository URL and the published path. If authentication blocks publishing, report the prepared local state and the exact command to run after `gh auth login`.

## Safety

- Never publish API keys, local temp bundles, raw model responses, or debug artifacts unless the user explicitly asks and the files are safe.
- Do not rewrite the source skill while publishing it.
- Do not delete unrelated files from a persistent local checkout. The script uses a temporary checkout by default.
