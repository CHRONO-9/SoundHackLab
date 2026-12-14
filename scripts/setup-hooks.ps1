# SoundHack Lab — Setup Git hooks (auto-push on commit) on this machine
git config core.hooksPath scripts/hooks
if ($LASTEXITCODE -eq 0) {
    Write-Host "PASS: Git hooks configured (core.hooksPath = scripts/hooks)." -ForegroundColor Green
} else {
    Write-Error "Failed to configure Git hooks."
    exit 1
}
