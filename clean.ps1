# clean.ps1
# Clean project from build artifacts and temp files.
#
# IMPORTANT: virtual environments (venv, .venv, env) are EXCLUDED.
# They contain compiled .pyd binaries (shiboken6, PySide6, numpy, pandas etc.)
# that MUST NOT be deleted — otherwise packages break.
#
# Usage (from project root, PowerShell):
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
#   .\clean.ps1

$ErrorActionPreference = "Continue"

# Regex: everything inside these folders is skipped by recursive search.
$excludePattern = '\\(venv|\.venv|env|env\.bak|venv\.bak)\\'

Write-Host "==> Cleaning build artifacts..." -ForegroundColor Cyan

$foldersToDelete = @("build", "dist", "installer_output")
foreach ($folder in $foldersToDelete) {
    if (Test-Path $folder) {
        Write-Host "    Deleting: $folder"
        Remove-Item -Recurse -Force $folder -ErrorAction SilentlyContinue
    } else {
        Write-Host "    Folder '$folder' not found." -ForegroundColor DarkGray
    }
}

Write-Host "==> Searching and deleting __pycache__ folders (excluding venv)..." -ForegroundColor Cyan
$pycacheDirs = Get-ChildItem -Path . -Recurse -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch $excludePattern }
if ($pycacheDirs) {
    foreach ($dir in $pycacheDirs) {
        Write-Host "    Deleting: $($dir.FullName)"
        Remove-Item -Recurse -Force $dir.FullName -ErrorAction SilentlyContinue
    }
} else {
    Write-Host "    No __pycache__ folders found." -ForegroundColor DarkGray
}

Write-Host "==> Deleting Python bytecode (.pyc, .pyo) outside venv..." -ForegroundColor Cyan
$tempFiles = Get-ChildItem -Path . -Recurse -File -Include *.pyc, *.pyo -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch $excludePattern }
if ($tempFiles) {
    foreach ($file in $tempFiles) {
        Remove-Item -Force $file.FullName -ErrorAction SilentlyContinue
    }
    Write-Host "    Deleted files: $($tempFiles.Count)"
} else {
    Write-Host "    No Python temp files found." -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "Done. Project cleaned. (venv untouched)" -ForegroundColor Green