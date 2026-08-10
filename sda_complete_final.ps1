# sda_complete_final.ps1
# 1 FILE DUY NHẤT - KIỂM TRA 43 HỆ THỐNG

Clear-Host
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host "🔍 KIỂM TRA 43 HỆ THỐNG SDA" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host ""

$sdaPath = "F:\SOCV3\SDA"

if (-not (Test-Path $sdaPath)) {
    Write-Host "❌ Không tìm thấy thư mục SDA" -ForegroundColor Red
    exit
}

$systems = @(
    "01_APP", "02_API", "03_AUTH", "04_USER", "05_ORDER",
    "06_PAYMENT", "07_INVENTORY", "08_MOBILE", "09_SHIPPING",
    "10_HUB", "11_NOTIFICATION", "12_ANALYTICS", "13_REPORT",
    "14_LOG", "15_AUDIT", "16_CONFIG", "17_SCHEDULER", "18_QUEUE",
    "19_SESSION", "20_FILE", "21_MEDIA", "22_TEMPLATE", "23_WORKFLOW",
    "24_RULE", "25_PERMISSION", "26_ROLE", "27_ORG", "28_MON",
    "29_NOC", "30_ROC", "31_TEAM", "32_PROJECT", "33_TASK",
    "34_COMMENT", "35_CACHE", "36_NTS", "37_BRS", "38_ADMIN",
    "39_ATTACHMENT", "40_HISTORY", "41_BACKUP", "42_RECOVERY", "43_DOCS"
)

$ready = 0
$partial = 0
$missing = 0

Write-Host ""
Write-Host ("{0,-12} {1,-8} {2,-15}" -f "System", "Files", "Status")
Write-Host ("-" * 40) -ForegroundColor Gray

foreach ($code in $systems) {
    $folder = Join-Path $sdaPath $code
    $count = 0
    
    if (Test-Path $folder) {
        if (Test-Path (Join-Path $folder "__init__.py")) { $count++ }
        
        $serviceFiles = Get-ChildItem -Path $folder -Filter "*service*.py" -ErrorAction SilentlyContinue | Where-Object { $_.Name -ne "__init__.py" }
        if ($serviceFiles.Count -gt 0) { 
            $count++
            try {
                $content = Get-Content $serviceFiles[0].FullName -Raw -ErrorAction SilentlyContinue
                if ($content) {
                    if ($content -match "def handle_message") { $count++ }
                    if ($content -match "def get_status") { $count++ }
                    if ($content -match "def send_message") { $count++ }
                    if ($content -match "def register") { $count++ }
                    if ($content -match "def broadcast") { $count++ }
                    if ($content -match "def health_check") { $count++ }
                    if ($content -match "def get_info") { $count++ }
                    if ($content -match "from hub import hub|import hub|HubMessage") { $count++ }
                }
            } catch {}
        }
        
        if (Test-Path (Join-Path $folder "models.py")) { $count++ }
        if (Test-Path (Join-Path $folder "exceptions.py")) { $count++ }
        if (Test-Path (Join-Path $folder "config.py")) { $count++ }
        if (Test-Path (Join-Path $folder "README.md")) { $count++ }
        
        if ($count -ge 8) {
            $status = "✅ READY"
            $color = "Green"
            $ready++
        } elseif ($count -ge 4) {
            $status = "⚠️ PARTIAL"
            $color = "Yellow"
            $partial++
        } else {
            $status = "📁 EMPTY"
            $color = "Gray"
            $missing++
        }
        
        Write-Host ("{0,-12} {1,-8} {2,-15}" -f $code, "$count/10", $status) -ForegroundColor $color
    } else {
        Write-Host ("{0,-12} {1,-8} {2,-15}" -f $code, "0/10", "❌ MISSING") -ForegroundColor Red
        $missing++
    }
}

Write-Host ""
Write-Host "=" * 40 -ForegroundColor Gray
Write-Host "📊 THỐNG KÊ" -ForegroundColor Cyan
Write-Host "   ✅ READY: $ready/43" -ForegroundColor Green
Write-Host "   ⚠️ PARTIAL: $partial/43" -ForegroundColor Yellow
Write-Host "   ❌ MISSING: $missing/43" -ForegroundColor Red

$percentage = if ($systems.Count -gt 0) { [math]::Round(($ready / $systems.Count) * 100, 1) } else { 0 }
Write-Host "   📈 TỶ LỆ: $percentage%" -ForegroundColor Cyan
Write-Host ""

if ($percentage -eq 100) {
    Write-Host "🎉 HOÀN HẢO! Tất cả 43 hệ thống đã sẵn sàng!" -ForegroundColor Green
} else {
    Write-Host "⚠️ Còn $partial hệ thống cần sửa" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================================================" -ForegroundColor Gray
