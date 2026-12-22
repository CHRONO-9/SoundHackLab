<#
.SYNOPSIS
NEUTRINO を使って scores/leadsheets_sinsy/*.musicxml（ひらがな移動ド単旋律）から
自然なAI歌声音源を一括生成し、audio/solfege/*.wav に配置します。

.EXAMPLE
powershell -ExecutionPolicy Bypass -File .\scripts\run_neutrino_solfege.ps1 -NeutrinoDir "C:\NEUTRINO" -ModelDir "MERROW"
powershell -ExecutionPolicy Bypass -File .\scripts\run_neutrino_solfege.ps1 -NeutrinoDir "C:\NEUTRINO" -ModelDir "MERROW" -Limit 3
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$NeutrinoDir,
    [string]$ModelDir = "MERROW",
    [int]$Limit = 0,
    [switch]$Overwrite
)

$ErrorActionPreference = "Stop"

$runBat = Join-Path $NeutrinoDir "Run.bat"
$nScoreDir = Join-Path $NeutrinoDir "score\musicxml"
$nOutDir = Join-Path $NeutrinoDir "output"

if (-not (Test-Path $runBat)) {
    Write-Error "Run.bat が見つかりません: $runBat"
}
if (-not (Test-Path $nScoreDir)) {
    New-Item -ItemType Directory -Force -Path $nScoreDir | Out-Null
}

$root = Split-Path -Parent $PSScriptRoot
$inDir = Join-Path $root "scores\leadsheets_sinsy"
$audioOutDir = Join-Path $root "audio\solfege"
New-Item -ItemType Directory -Force -Path $audioOutDir | Out-Null

$files = Get-ChildItem -Path $inDir -Filter "*.musicxml" | Sort-Object Name
if ($Limit -gt 0) {
    $files = $files | Select-Object -First $Limit
}

$origRunBat = Get-Content -Path $runBat -Raw -Encoding Default
$tempBat = Join-Path $NeutrinoDir "_run_solfege_tmp.bat"

$done = 0
$skipped = 0
foreach ($f in $files) {
    $base = [System.IO.Path]::GetFileNameWithoutExtension($f.Name)
    $destWav = Join-Path $audioOutDir "$base.wav"
    if (-not $Overwrite -and (Test-Path $destWav)) {
        Write-Host "[SKIP] $base (already exists)"
        $skipped++
        continue
    }

    Write-Host "[$($done + $skipped + 1)/$($files.Count)] Synthesizing $base with NEUTRINO ($ModelDir)..."
    Copy-Item -Path $f.FullName -Destination (Join-Path $nScoreDir "$base.musicxml") -Force

    # Prepare temp Run.bat without interactive pause
    $batText = $origRunBat
    $batText = [regex]::Replace($batText, '(?im)^set\s+BASENAME=.*$', "set BASENAME=$base")
    $batText = [regex]::Replace($batText, '(?im)^set\s+ModelDir=.*$', "set ModelDir=$ModelDir")
    $batText = [regex]::Replace($batText, '(?im)^\s*pause\s*$', '')
    Set-Content -Path $tempBat -Value $batText -Encoding Default

    Push-Location $NeutrinoDir
    try {
        & cmd.exe /c "`"$tempBat`""
        if ($LASTEXITCODE -ne 0) {
            Write-Warning "NEUTRINO exited with code $LASTEXITCODE for $base"
        }
    } finally {
        Pop-Location
    }

    $synWav = Join-Path $nOutDir "${base}_syn.wav"
    $rawWav = Join-Path $nOutDir "${base}.wav"
    if (Test-Path $synWav) {
        Copy-Item -Path $synWav -Destination $destWav -Force
        $done++
        Write-Host "  -> saved $destWav" -ForegroundColor Green
    } elseif (Test-Path $rawWav) {
        Copy-Item -Path $rawWav -Destination $destWav -Force
        $done++
        Write-Host "  -> saved $destWav" -ForegroundColor Green
    } else {
        Write-Warning "出力WAVが見つかりませんでした: $synWav"
    }
}

if (Test-Path $tempBat) {
    Remove-Item -Path $tempBat -Force -ErrorAction SilentlyContinue
}

Write-Host "完了: 新規生成 $done 曲 / スキップ $skipped 曲 -> $audioOutDir"
