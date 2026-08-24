# NaC Schema Weekly Update
# Checks for upstream changes, pulls if available, regenerates docs.
# Runs as a Windows Scheduled Task every Monday at 08:00.

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$logFile = Join-Path $scriptDir "update_log.txt"

function Write-Log {
    param([string]$Message)
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $entry = "[$timestamp] $Message"
    Add-Content -Path $logFile -Value $entry
    Write-Host $entry
}

Set-Location $scriptDir

Write-Log "=== NaC Schema Update Check Started ==="

# Fetch upstream
try {
    $fetchOutput = git fetch origin main 2>&1
    Write-Log "Fetch complete."
} catch {
    Write-Log "ERROR: git fetch failed - $_"
    exit 1
}

# Compare hashes
$localHash = (git rev-parse HEAD).Trim()
$remoteHash = (git rev-parse origin/main).Trim()

if ($localHash -eq $remoteHash) {
    Write-Log "No changes detected. Local is up to date ($($localHash.Substring(0,12)))."
    Write-Log "=== Done ==="
    exit 0
}

Write-Log "UPDATE FOUND: local=$($localHash.Substring(0,12)) remote=$($remoteHash.Substring(0,12))"

# Show new commits
$newCommits = git log --oneline "$localHash..$remoteHash" 2>&1
Write-Log "New commits:"
foreach ($line in $newCommits -split "`n") {
    Write-Log "  $line"
}

# Pull changes
try {
    $pullOutput = git pull origin main 2>&1
    Write-Log "Pull complete."
} catch {
    Write-Log "ERROR: git pull failed - $_"
    exit 1
}

# Regenerate docs
try {
    $pythonOutput = python generate_docs.py 2>&1
    foreach ($line in $pythonOutput -split "`n") {
        Write-Log "  $line"
    }
    Write-Log "Docs regenerated successfully."
} catch {
    Write-Log "ERROR: doc generation failed - $_"
    exit 1
}

Write-Log "=== Update Complete ==="
