<#
.SYNOPSIS
MuseScore 4 を使って scores/leadsheets/*.musicxml をすべて PDF に一括清書します。
#>
param(
    [string]$MuseScorePath = "C:\Program Files\MuseScore 4\bin\MuseScore4.exe"
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path $MuseScorePath)) {
    Write-Error "MuseScore 4 が見つかりません: $MuseScorePath"
}

$root = Split-Path -Parent $PSScriptRoot
$inDir = Join-Path $root "scores\leadsheets"
$outDir = Join-Path $inDir "pdf"
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$files = Get-ChildItem -Path $inDir -Filter "*.musicxml" | Sort-Object Name
$jobs = @()
foreach ($f in $files) {
    $pdfName = [System.IO.Path]::ChangeExtension($f.Name, ".pdf")
    $jobs += @{
        in  = $f.FullName
        out = (Join-Path $outDir $pdfName)
    }
}

$jobFile = Join-Path $env:TEMP "musescore_leadsheets_job.json"
$jobs | ConvertTo-Json -Depth 3 | Set-Content -Path $jobFile -Encoding UTF8

Write-Host "MuseScore 4 で $($jobs.Count) 曲の PDF 清書を開始します..."
$proc = Start-Process -FilePath $MuseScorePath -ArgumentList "-j", "`"$jobFile`"" -Wait -PassThru
if ($proc.ExitCode -ne 0) {
    Write-Error "MuseScore 4 バッチ処理がエラー終了しました (ExitCode: $($proc.ExitCode))"
}

Write-Host "完了: $outDir"
