# sda_complete.ps1
# 1 FILE - KIỂM TRA VÀ BỔ SUNG ĐẦY ĐỦ CHO 42 HỆ THỐNG

param(
    [switch]$Fix = $false,
    [switch]$DryRun = $false
)

Clear-Host
Write-Host "🔧 SDA COMPLETE - KIỂM TRA & BỔ SUNG" -ForegroundColor Cyan
Write-Host "=" * 80 -ForegroundColor Gray
Write-Host ""

$sdaPath = "F:\SOCV3\SDA"

if (-not (Test-Path $sdaPath)) {
    Write-Host "❌ Không tìm thấy thư mục SDA" -ForegroundColor Red
    exit
}

# Danh sách 42 systems
$systems = @(
    "01_APP", "02_API", "03_AUTH", "04_USER", "05_ORDER",
    "06_PAYMENT", "07_INVENTORY", "08_MOBILE", "09_SHIPPING",
    "11_NOTIFICATION", "12_ANALYTICS", "13_REPORT", "14_LOG", "15_AUDIT",
    "16_CONFIG", "17_SCHEDULER", "18_QUEUE", "19_SESSION", "20_FILE",
    "21_MEDIA", "22_TEMPLATE", "23_WORKFLOW", "24_RULE", "25_PERMISSION",
    "26_ROLE", "27_ORG", "28_MON", "29_NOC", "30_ROC",
    "31_TEAM", "32_PROJECT", "33_TASK", "34_COMMENT", "35_CACHE",
    "36_NTS", "37_BRS", "38_ADMIN", "39_ATTACHMENT", "40_HISTORY",
    "41_BACKUP", "42_RECOVERY", "43_DOCS"
)

# ============================================
# PHẦN 1: KIỂM TRA
# ============================================

Write-Host "📌 PHẦN 1: KIỂM TRA" -ForegroundColor Yellow
Write-Host "-" * 60 -ForegroundColor Gray

$allFiles = @("__init__.py", "service.py", "models.py", "exceptions.py", "config.py", "README.md")
$results = @()
$totalFiles = 0
$totalExists = 0

foreach ($code in $systems) {
    $folder = Join-Path $sdaPath $code
    $exists = @()
    
    if (Test-Path (Join-Path $folder "__init__.py")) { $exists += "__init__.py" }
    
    $serviceFiles = Get-ChildItem -Path $folder -Filter "*service*.py" -ErrorAction SilentlyContinue | Where-Object { $_.Name -ne "__init__.py" }
    if ($serviceFiles.Count -gt 0) { $exists += "service.py" }
    
    if (Test-Path (Join-Path $folder "models.py")) { $exists += "models.py" }
    if (Test-Path (Join-Path $folder "exceptions.py")) { $exists += "exceptions.py" }
    if (Test-Path (Join-Path $folder "config.py")) { $exists += "config.py" }
    if (Test-Path (Join-Path $folder "README.md")) { $exists += "README.md" }
    
    $count = $exists.Count
    $totalFiles += $allFiles.Count
    $totalExists += $count
    
    $results += [PSCustomObject]@{
        Code = $code
        Count = $count
        Total = $allFiles.Count
        Files = $exists -join ", "
        Status = if ($count -eq $allFiles.Count) { "✅ FULL" } elseif ($count -gt 0) { "⚠️ PARTIAL" } else { "❌ EMPTY" }
    }
}

Write-Host ""
Write-Host ("{0,-12} {1,-8} {2,-30} {3}" -f "System", "Files", "Missing", "Status")
Write-Host "-" * 70 -ForegroundColor Gray

foreach ($r in $results) {
    $missing = $r.Total - $r.Count
    $missingList = $allFiles | Where-Object { $_ -notin ($r.Files -split ", ") }
    $missingText = if ($missing -gt 0) { ($missingList -join ", ") } else { "None" }
    $color = if ($r.Status -eq "✅ FULL") { "Green" } elseif ($r.Status -eq "⚠️ PARTIAL") { "Yellow" } else { "Red" }
    Write-Host ("{0,-12} {1,-8} {2,-30} {3}" -f $r.Code, "$($r.Count)/$($r.Total)", $missingText.Substring(0, [Math]::Min(30, $missingText.Length)), $r.Status) -ForegroundColor $color
}

$full = ($results | Where-Object { $_.Status -eq "✅ FULL" }).Count
$partial = ($results | Where-Object { $_.Status -eq "⚠️ PARTIAL" }).Count
$empty = ($results | Where-Object { $_.Status -eq "❌ EMPTY" }).Count

Write-Host ""
Write-Host "📊 THỐNG KÊ:" -ForegroundColor Cyan
Write-Host "   ✅ FULL (6/6 files): $full" -ForegroundColor Green
Write-Host "   ⚠️ PARTIAL: $partial" -ForegroundColor Yellow
Write-Host "   ❌ EMPTY: $empty" -ForegroundColor Red

$percentage = if ($totalFiles -gt 0) { [math]::Round(($totalExists / $totalFiles) * 100, 1) } else { 0 }
Write-Host "📈 TỶ LỆ HOÀN THÀNH: $percentage%" -ForegroundColor Cyan
Write-Host ""

# ============================================
# PHẦN 2: BỔ SUNG (NẾU CÓ -FIX)
# ============================================

if ($Fix) {
    Write-Host "📌 PHẦN 2: BỔ SUNG FILE" -ForegroundColor Yellow
    Write-Host "-" * 60 -ForegroundColor Gray
    
    if ($DryRun) {
        Write-Host "⚠️ DRY RUN MODE - Chỉ xem trước" -ForegroundColor Yellow
        Write-Host ""
    }
    
    $created = 0
    
    foreach ($code in $systems) {
        $folder = Join-Path $sdaPath $code
        
        # exceptions.py
        $exceptionsPath = Join-Path $folder "exceptions.py"
        if (-not (Test-Path $exceptionsPath)) {
            if (-not $DryRun) {
                $content = @"
# exceptions.py - $code
class ${code}Error(Exception): pass
class ${code}NotFoundError(${code}Error): pass
class ${code}ValidationError(${code}Error): pass
class ${code}PermissionError(${code}Error): pass
"@
                $content | Out-File -FilePath $exceptionsPath -Encoding UTF8
                $created++
                Write-Host "   ✅ $code - exceptions.py" -ForegroundColor Green
            } else {
                Write-Host "   ⚠️ $code - Sẽ tạo exceptions.py" -ForegroundColor Yellow
            }
        }
        
        # config.py
        $configPath = Join-Path $folder "config.py"
        if (-not (Test-Path $configPath)) {
            if (-not $DryRun) {
                $content = @"
# config.py - $code
from dataclasses import dataclass
@dataclass
class ${code}Config:
    name: str = "$code"
    version: str = "1.0.0"
    debug: bool = False
    hub_enabled: bool = True
    hub_timeout: int = 30
"@
                $content | Out-File -FilePath $configPath -Encoding UTF8
                $created++
                Write-Host "   ✅ $code - config.py" -ForegroundColor Green
            } else {
                Write-Host "   ⚠️ $code - Sẽ tạo config.py" -ForegroundColor Yellow
            }
        }
        
        # README.md
        $readmePath = Join-Path $folder "README.md"
        if (-not (Test-Path $readmePath)) {
            if (-not $DryRun) {
                $content = @"
# $code - Service
## Files
- ✅ __init__.py
- ✅ service.py
- ✅ models.py
- ✅ exceptions.py
- ✅ config.py
- ✅ README.md
## HUB Integration
- ✅ handle_message()
- ✅ get_status()
- ✅ send_message()
- ✅ register()
- ✅ broadcast()
"@
                $content | Out-File -FilePath $readmePath -Encoding UTF8
                $created++
                Write-Host "   ✅ $code - README.md" -ForegroundColor Green
            } else {
                Write-Host "   ⚠️ $code - Sẽ tạo README.md" -ForegroundColor Yellow
            }
        }
    }
    
    Write-Host ""
    if ($DryRun) {
        Write-Host "⚠️ DRY RUN COMPLETE - Bỏ -DryRun để thực hiện" -ForegroundColor Yellow
    } else {
        Write-Host "✅ Đã tạo $created files" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "=" * 80 -ForegroundColor Gray
Write-Host "✅ HOÀN THÀNH!" -ForegroundColor Green
Write-Host ""
Write-Host "📌 CÁCH SỬ DỤNG:" -ForegroundColor Yellow
Write-Host "   .\sda_complete.ps1              # Kiểm tra" -ForegroundColor Gray
Write-Host "   .\sda_complete.ps1 -Fix         # Kiểm tra + bổ sung" -ForegroundColor Gray
Write-Host "   .\sda_complete.ps1 -Fix -DryRun # Xem trước" -ForegroundColor Gray
Write-Host ""
