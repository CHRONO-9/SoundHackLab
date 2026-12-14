# SoundHack Lab — Site Verification Script
$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$errors = @()

Write-Host "=== SoundHack Lab Verification ===" -ForegroundColor Cyan

# Check required core files
$requiredFiles = @(
    "index.html",
    "article-template.html",
    "css\style.css",
    "js\piano-dock.js",
    "js\articles-data.js",
    "images\bg-nature.jpg"
)

foreach ($f in $requiredFiles) {
    $path = Join-Path $root $f
    if (-not (Test-Path $path)) {
        $errors += "Missing core file: $f"
    }
}

# Check all HTML files (excluding template and drafts)
$htmlFiles = Get-ChildItem -Path $root -Filter "*.html" | Where-Object { $_.Name -ne "article-template.html" }

foreach ($file in $htmlFiles) {
    $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8

    if ($content -notmatch 'css/style\.css') {
        $errors += "$($file.Name): Missing css/style.css link"
    }
    if ($content -notmatch 'js/piano-dock\.js') {
        $errors += "$($file.Name): Missing js/piano-dock.js script"
    }
    if ($content -notmatch 'id="piano-dock"') {
        $errors += "$($file.Name): Missing #piano-dock element"
    }
    if ($content -notmatch 'class="bg-landscape"') {
        $errors += "$($file.Name): Missing .bg-landscape element"
    }
    if ($content -match '\{\{[A-Z0-9_]+\}\}') {
        $errors += "$($file.Name): Unreplaced template placeholder found"
    }
    if ($file.Name -match '^(article-\d+|column-\d+)\.html$') {
        if ($content -notmatch 'js/articles-data\.js') {
            $errors += "$($file.Name): Missing js/articles-data.js script"
        }
        if ($content -notmatch 'id="related-nav"') {
            $errors += "$($file.Name): Missing #related-nav element"
        }
    }
}

# Check articles-data.js link integrity if node is available
if (Get-Command node -ErrorAction SilentlyContinue) {
    $dataCheck = node -e "
      const fs = require('fs');
      const window = {};
      eval(fs.readFileSync('js/articles-data.js', 'utf8'));
      const all = [...(window.SOUNDHACK_ARTICLES || []), ...(window.SOUNDHACK_COLUMNS || [])];
      const ids = new Set(all.map(x => x.id));
      const bad = [];
      for (const item of all) {
        for (const key of ['prereq', 'related']) {
          for (const ref of (item[key] || [])) {
            if (!ids.has(ref)) bad.push(item.id + '.' + key + ' -> ' + ref);
            if (ref === item.id) bad.push(item.id + '.' + key + ' -> self');
          }
        }
        if (item.url && !fs.existsSync(item.url)) bad.push(item.id + ' missing file ' + item.url);
      }
      if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
      console.log('articles-data.js OK (' + all.length + ' items)');
    " 2>&1
    if ($LASTEXITCODE -ne 0) {
        $errors += "articles-data.js integrity check failed: $dataCheck"
    }
}

if ($errors.Count -eq 0) {
    Write-Host "PASS: All $($htmlFiles.Count) HTML files and core assets verified (0 errors)." -ForegroundColor Green
    exit 0
} else {
    Write-Host "FAIL: $($errors.Count) error(s) found:" -ForegroundColor Red
    $errors | ForEach-Object { Write-Host " - $_" -ForegroundColor Red }
    exit 1
}
