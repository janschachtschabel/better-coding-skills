# Install the better-coding skills for Claude Code, OpenAI Codex, Cursor, and Windsurf.
#
# Installs into BOTH .claude/skills and .agents/skills — together these two
# locations are read by all four tools:
#   .claude/skills  -> Claude Code (also read by Cursor and Windsurf)
#   .agents/skills  -> OpenAI Codex, Cursor, Windsurf
#
# Usage:
#   .\install.ps1                    # global: available in ALL coding sessions
#   .\install.ps1 -Project           # project only (current directory)
#   .\install.ps1 -Project -Path X   # project only (directory X)
param(
    [switch]$Project,
    [string]$Path = "."
)
$ErrorActionPreference = "Stop"

$src = Join-Path $PSScriptRoot "skills"
if (-not (Test-Path $src)) { throw "skills/ not found next to install.ps1 - run from the repo root" }

$base = if ($Project) { (Resolve-Path $Path).Path } else { $HOME }

foreach ($rel in @(".claude\skills", ".agents\skills")) {
    $dest = Join-Path $base $rel
    New-Item -ItemType Directory -Force $dest | Out-Null
    Copy-Item -Recurse -Force (Join-Path $src "*") $dest
    Write-Host "installed -> $dest"
}

Write-Host ""
Write-Host "Done. Restart your coding tool (or start a new session) to pick up the skills."
Write-Host "Verify: ask 'how do the better-coding skills work?' - /better-coding-help should load."
