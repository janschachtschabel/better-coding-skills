# Thin wrapper for install.py; legacy -Project/-Path remain supported.
param(
    [switch]$Project,
    [string]$Path = ".",
    [switch]$Global,
    [ValidateSet("claude", "codex", "cursor", "windsurf", "standard", "all")]
    [string]$Targets = "standard",
    [ValidateSet("core", "all")]
    [string]$Profile = "core",
    [string[]]$Skills,
    [switch]$Replace,
    [switch]$MigrateRetired,
    [switch]$DryRun,
    [switch]$Yes
)
$ErrorActionPreference = "Stop"
if ($Project -and $Global) { throw "Choose -Project or -Global." }
if ($Skills -and $PSBoundParameters.ContainsKey("Profile")) {
    throw "Choose -Skills or -Profile."
}
$pythonCommand = Get-Command python -ErrorAction SilentlyContinue
$prefixArgs = @()
if (-not $pythonCommand) {
    $pythonCommand = Get-Command py -ErrorAction SilentlyContinue
    $prefixArgs = @("-3")
}
if (-not $pythonCommand) { throw "Python 3.8+ is required." }
$installerArgs = @((Join-Path $PSScriptRoot "install.py"), "--targets", $Targets)
if ($Skills) { $installerArgs += @("--skills") + $Skills }
else { $installerArgs += @("--profile", $Profile) }
if ($Project) { $installerArgs += @("--project", $Path) }
if ($Global) { $installerArgs += "--global" }
if ($Replace) { $installerArgs += "--replace" }
if ($MigrateRetired) { $installerArgs += "--migrate-retired" }
if ($DryRun) { $installerArgs += "--dry-run" }
if ($Yes) { $installerArgs += "--yes" }
& $pythonCommand.Source @prefixArgs @installerArgs
exit $LASTEXITCODE
