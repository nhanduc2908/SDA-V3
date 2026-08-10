# RENAME SYSTEMS TO STANDARD NAMES
# Generated: 08/08/2026 17:08:15

$sdaPath = "F:\SOCV3\SDA"

# Backup first
Write-Host "Creating backup..." -ForegroundColor Yellow
$backupPath = "F:\SOCV3\SDA_BACKUP_20260808_170815"
Copy-Item -Path $sdaPath -Destination $backupPath -Recurse
Write-Host "✅ Backup created at: $backupPath" -ForegroundColor Green

# Rename folders
Write-Host "Renaming: 01_CORE → 01_APP" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\01_CORE" -NewName "01_APP" -ErrorAction SilentlyContinue
Write-Host "Renaming: 02_DATABASE → 02_API" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\02_DATABASE" -NewName "02_API" -ErrorAction SilentlyContinue
Write-Host "Renaming: 03_API → 03_AUTH" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\03_API" -NewName "03_AUTH" -ErrorAction SilentlyContinue
Write-Host "Renaming: 04_SHARED → 04_USER" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\04_SHARED" -NewName "04_USER" -ErrorAction SilentlyContinue
Write-Host "Renaming: 05_CONFIG → 05_ORDER" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\05_CONFIG" -NewName "05_ORDER" -ErrorAction SilentlyContinue
Write-Host "Renaming: 06_GUI → 06_PAYMENT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\06_GUI" -NewName "06_PAYMENT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 07_WUI → 07_INVENTORY" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\07_WUI" -NewName "07_INVENTORY" -ErrorAction SilentlyContinue
Write-Host "Renaming: 08_DASHBOARD → 08_MOBILE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\08_DASHBOARD" -NewName "08_MOBILE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 09_MOBILE → 09_SHIPPING" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\09_MOBILE" -NewName "09_SHIPPING" -ErrorAction SilentlyContinue
Write-Host "Renaming: 11_INT → 11_NOTIFICATION" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\11_INT" -NewName "11_NOTIFICATION" -ErrorAction SilentlyContinue
Write-Host "Renaming: 12_PLUGINS → 12_ANALYTICS" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\12_PLUGINS" -NewName "12_ANALYTICS" -ErrorAction SilentlyContinue
Write-Host "Renaming: 13_CACHE → 13_REPORT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\13_CACHE" -NewName "13_REPORT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 14_SOC → 14_LOG" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\14_SOC" -NewName "14_LOG" -ErrorAction SilentlyContinue
Write-Host "Renaming: 15_SECURITY → 15_AUDIT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\15_SECURITY" -NewName "15_AUDIT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 16_UMS → 16_CONFIG" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\16_UMS" -NewName "16_CONFIG" -ErrorAction SilentlyContinue
Write-Host "Renaming: 17_AMS → 17_SCHEDULER" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\17_AMS" -NewName "17_SCHEDULER" -ErrorAction SilentlyContinue
Write-Host "Renaming: 18_AUD → 18_QUEUE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\18_AUD" -NewName "18_QUEUE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 19_LOG → 19_SESSION" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\19_LOG" -NewName "19_SESSION" -ErrorAction SilentlyContinue
Write-Host "Renaming: 20_DBADC → 20_FILE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\20_DBADC" -NewName "20_FILE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 21_SDAIS → 21_MEDIA" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\21_SDAIS" -NewName "21_MEDIA" -ErrorAction SilentlyContinue
Write-Host "Renaming: 22_ANALYTICS → 22_TEMPLATE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\22_ANALYTICS" -NewName "22_TEMPLATE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 23_SEARCH → 23_WORKFLOW" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\23_SEARCH" -NewName "23_WORKFLOW" -ErrorAction SilentlyContinue
Write-Host "Renaming: 24_DMS → 24_RULE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\24_DMS" -NewName "24_RULE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 25_FMS → 25_PERMISSION" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\25_FMS" -NewName "25_PERMISSION" -ErrorAction SilentlyContinue
Write-Host "Renaming: 26_KMS → 26_ROLE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\26_KMS" -NewName "26_ROLE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 27_RMS → 27_ORG" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\27_RMS" -NewName "27_ORG" -ErrorAction SilentlyContinue
Write-Host "Renaming: 28_EXIM → 28_MON" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\28_EXIM" -NewName "28_MON" -ErrorAction SilentlyContinue
Write-Host "Renaming: 29_WFS → 29_NOC" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\29_WFS" -NewName "29_NOC" -ErrorAction SilentlyContinue
Write-Host "Renaming: 30_TASK → 30_ROC" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\30_TASK" -NewName "30_ROC" -ErrorAction SilentlyContinue
Write-Host "Renaming: 31_SCHEDULER → 31_TEAM" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\31_SCHEDULER" -NewName "31_TEAM" -ErrorAction SilentlyContinue
Write-Host "Renaming: 32_QUEUE → 32_PROJECT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\32_QUEUE" -NewName "32_PROJECT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 33_MON → 33_TASK" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\33_MON" -NewName "33_TASK" -ErrorAction SilentlyContinue
Write-Host "Renaming: 34_NOC → 34_COMMENT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\34_NOC" -NewName "34_COMMENT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 35_ROC → 35_CACHE" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\35_ROC" -NewName "35_CACHE" -ErrorAction SilentlyContinue
Write-Host "Renaming: 39_DEPLOY → 39_ATTACHMENT" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\39_DEPLOY" -NewName "39_ATTACHMENT" -ErrorAction SilentlyContinue
Write-Host "Renaming: 40_TRANSLATION → 40_HISTORY" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\40_TRANSLATION" -NewName "40_HISTORY" -ErrorAction SilentlyContinue
Write-Host "Renaming: 41_PAYMENT → 41_BACKUP" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\41_PAYMENT" -NewName "41_BACKUP" -ErrorAction SilentlyContinue
Write-Host "Renaming: 42_TESTS → 42_RECOVERY" -ForegroundColor Yellow
Rename-Item -Path "$sdaPath\42_TESTS" -NewName "42_RECOVERY" -ErrorAction SilentlyContinue
Write-Host ""
Write-Host "✅ RENAME COMPLETE!" -ForegroundColor Green
Write-Host "📁 New structure:" -ForegroundColor Yellow
Get-ChildItem -Path $sdaPath -Directory | Sort-Object Name | ForEach-Object { Write-Host "   - $(.Name)" -ForegroundColor Gray }
