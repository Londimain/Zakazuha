# setup_env.ps1
# Creates virtual environment and installs dependencies for "Zakazuha" project.
#
# Usage (from project root, PowerShell):
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
#   .\setup_env.ps1
#
# Requirements: Windows, Python 3.12+ (numpy 2.5.4 / pandas 3.1.0 require it).

$ErrorActionPreference = "Stop"

Write-Host "==> Looking for Python 3.12+ ..." -ForegroundColor Cyan

# Prefer py launcher: 3.14 > 3.13 > 3.12
$selectedPy = $null
$selectedVer = $null
foreach ($ver in @("3.14", "3.13", "3.12")) {
    try {
        $null = & py "-$ver" --version 2>&1
        if ($LASTEXITCODE -eq 0) {
            $selectedPy = "py -$ver"
            $selectedVer = $ver
            Write-Host "    Found Python $ver via py launcher" -ForegroundColor Green
            break
        }
    } catch { }
}

if (-not $selectedPy) {
    Write-Host "ERROR: Python 3.12+ not found." -ForegroundColor Red
    Write-Host "Install Python 3.12, 3.13 or 3.14 from:" -ForegroundColor Yellow
    Write-Host "    https://www.python.org/downloads/windows/" -ForegroundColor Yellow
    Write-Host "During installation check 'Add python.exe to PATH'." -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Currently installed versions:" -ForegroundColor Yellow
    try { py -0 } catch { Write-Host "    (py launcher not available)" }
    exit 1
}

Write-Host "==> Creating virtual environment 'venv' with Python $selectedVer ..." -ForegroundColor Cyan
if (Test-Path ".\venv") {
    Write-Host "    Folder 'venv' already exists. Remove it manually for a clean rebuild:" -ForegroundColor Yellow
    Write-Host "        Remove-Item -Recurse -Force venv" -ForegroundColor Yellow
} else {
    Invoke-Expression "$selectedPy -m venv venv"
}

Write-Host "==> Activating venv ..." -ForegroundColor Cyan
. .\venv\Scripts\Activate.ps1

$pyPath = (Get-Command python).Source
Write-Host "    Interpreter: $pyPath" -ForegroundColor Green
$pyVersion = & python --version 2>&1
Write-Host "    Version:     $pyVersion" -ForegroundColor Green

Write-Host "==> Upgrading pip, setuptools, wheel ..." -ForegroundColor Cyan
python -m pip install --upgrade pip setuptools wheel

Write-Host "==> Installing dependencies from requirements.txt ..." -ForegroundColor Cyan
python -m pip install -r requirements.txt

Write-Host "==> Verifying key imports ..." -ForegroundColor Cyan
python -c "import PySide6, pandas, numpy, openpyxl, xlrd, requests, chardet; print('OK: all key modules imported')"

Write-Host ""
Write-Host "Done." -ForegroundColor Green
Write-Host "Run the app:" -ForegroundColor Green
Write-Host "    python main.py" -ForegroundColor Green