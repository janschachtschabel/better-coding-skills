# Windsurf / Cascade

From the selected version of this repository:

    python install.py --project /path/to/project --targets windsurf --dry-run
    python install.py --project /path/to/project --targets windsurf

For your local user, replace --project DIR with --global.
The core profile installs plan, workflow, review and audit.
Use --profile all for all six or --skills debug frontend for selected additions.

| Scope | Location |
| --- | --- |
| Project | .windsurf/skills/ |
| Local user | ~/.codeium/windsurf/skills/ |

On Windows, use the corresponding directory under your Windows user profile.
These paths describe local discovery; remote/account installations may differ.

Check the skills picker and invoke @better-coding-plan with a planning request.
No boot or activation marker is required. Avoid duplicate copies; do not assume
another host's precedence rules apply.

Updates use --replace; v2 removal from discovery also uses --migrate-retired.
Both support --dry-run and preserve backups outside the skill directory.

[Installer options and recovery](../../INSTALL.md) ·
[Migration](../migration-v3.md) · [Official documentation](https://docs.devin.ai/desktop/cascade/skills)

Paths checked against official documentation on 2026-09-10.
