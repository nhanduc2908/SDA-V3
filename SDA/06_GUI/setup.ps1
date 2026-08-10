# setup.ps1 - Cài đặt môi trường
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  CÀI ĐẶT MÔI TRƯỜNG 06_GUI" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Kiểm tra Python
Write-Host "🔍 Kiểm tra Python..." -ForegroundColor Yellow
 = python --version 2>&1
if (0 -eq 0) {
    Write-Host "✅ Python: " -ForegroundColor Green
} else {
    Write-Host "❌ Python chưa được cài đặt!" -ForegroundColor Red
    exit
}

# Tạo virtual environment
Write-Host ""
Write-Host "📦 Tạo virtual environment..." -ForegroundColor Yellow
python -m venv venv
if (Test-Path "venv") {
    Write-Host "✅ Virtual environment đã được tạo" -ForegroundColor Green
}

# Cài đặt dependencies
Write-Host ""
Write-Host "📦 Cài đặt dependencies..." -ForegroundColor Yellow
.\venv\Scripts\activate
pip install -r requirements.txt

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✅ CÀI ĐẶT HOÀN TẤT!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Chạy ứng dụng: .\run.ps1" -ForegroundColor Yellow
