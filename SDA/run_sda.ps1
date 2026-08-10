# ============================================================
# run_sda.ps1 - Chạy SDA với giao diện mới
# ============================================================

$RootPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $RootPath

Write-Host @"
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║     🚀 SDA - Smart Data Analysis System                   ║
║          Version 3.0.0 · Enterprise Edition               ║
║          10 Role Access Control · Demo Portal             ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"@ -ForegroundColor Cyan

Write-Host "`n⚡ QUICK DEMO ACCESS (password: demo123):" -ForegroundColor Yellow
Write-Host "  👑 demo_superadmin  ⚙️ demo_sysadmin   🔒 demo_secadmin" -ForegroundColor White
Write-Host "  🗄️ demo_dba         📊 demo_opsmanager 👥 demo_teamleader" -ForegroundColor White
Write-Host "  📈 demo_analyst     🖥️ demo_operator   👤 demo_user" -ForegroundColor White
Write-Host "  👋 demo_guest" -ForegroundColor White

Write-Host "`n🔄 Đang khởi động hệ thống..." -ForegroundColor Yellow

try {
    python main.py
} catch {
    Write-Host "`n❌ Lỗi: $_" -ForegroundColor Red
    Write-Host "Đảm bảo đã cài Python và PyQt5:" -ForegroundColor Yellow
    Write-Host "  pip install PyQt5" -ForegroundColor White
    Read-Host "`nPress Enter to exit"
}
