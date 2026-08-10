Write-Host @"
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║     🔍 KIỂM TRA MÔI TRƯỜNG SDA v3.0                      ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"@ -ForegroundColor Cyan
$RootPath = "F:\SOCV3\SDA"
try { $py = python --version 2>&1; Write-Host "✅ Python: $py" -ForegroundColor Green }
catch { Write-Host "❌ Python chưa cài!" -ForegroundColor Red; exit }
try { python -c "import PyQt5" 2>&1; Write-Host "✅ PyQt5: Đã cài" -ForegroundColor Green }
catch { Write-Host "❌ PyQt5 chưa cài! pip install PyQt5" -ForegroundColor Red }
$Files = @("main.py", "users.json", "gui\login_window.py", "gui\main_window.py")
Write-Host "`n📁 Kiểm tra file:" -ForegroundColor Yellow
foreach ($f in $Files) {
    $p = Join-Path $RootPath $f
    if (Test-Path $p) { Write-Host "  ✅ $f" -ForegroundColor Green }
    else { Write-Host "  ❌ $f" -ForegroundColor Red }
}
Read-Host "`nPress Enter to exit"
