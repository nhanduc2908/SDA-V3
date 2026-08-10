# setup.ps1
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  SETUP ENVIRONMENT 06_GUI" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Checking Python..." -ForegroundColor Yellow
$python_version = python --version 2>&1
if ($LASTEXITCODE -eq 0) {
    Write-Host "Python: $python_version" -ForegroundColor Green
} else {
    Write-Host "Python not installed!" -ForegroundColor Red
    exit
}

Write-Host "Creating virtual environment..." -ForegroundColor Yellow
python -m venv venv
if (Test-Path "venv") {
    Write-Host "Virtual environment created" -ForegroundColor Green
}

Write-Host "Installing dependencies..." -ForegroundColor Yellow
.\venv\Scripts\activate
pip install -r requirements.txt

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "SETUP COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Run: .\run.ps1" -ForegroundColor Yellow
