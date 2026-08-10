# CLEANUP SCRIPT - Generated 08/08/2026 17:08:51
# WARNING: This will DELETE folders!

$sdaPath = "F:\SOCV3\SDA"

Write-Host "🗑️ STARTING CLEANUP..." -ForegroundColor Red
Write-Host ""

# 1. Create backup
$backupPath = "F:\SOCV3\SDA_BACKUP_CLEANUP_20260808_170851"
Write-Host "📁 Creating backup: $backupPath" -ForegroundColor Yellow
Copy-Item -Path $sdaPath -Destination $backupPath -Recurse
Write-Host "✅ Backup created!" -ForegroundColor Green
Write-Host ""

# 2. Delete unnecessary foldersWrite-Host "🗑️ Deleting: .pytest_cache" -ForegroundColor Red
Remove-Item -Path "$sdaPath\.pytest_cache" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: __pycache__" -ForegroundColor Red
Remove-Item -Path "$sdaPath\__pycache__" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 00_CORE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\00_CORE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 01_CORE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\01_CORE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 01_DATABASE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\01_DATABASE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 02_DATABASE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\02_DATABASE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 03_API" -ForegroundColor Red
Remove-Item -Path "$sdaPath\03_API" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 03_SHARED" -ForegroundColor Red
Remove-Item -Path "$sdaPath\03_SHARED" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 04_CONFIG" -ForegroundColor Red
Remove-Item -Path "$sdaPath\04_CONFIG" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 04_SHARED" -ForegroundColor Red
Remove-Item -Path "$sdaPath\04_SHARED" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 05_CONFIG" -ForegroundColor Red
Remove-Item -Path "$sdaPath\05_CONFIG" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 05_GUI" -ForegroundColor Red
Remove-Item -Path "$sdaPath\05_GUI" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 06_GUI" -ForegroundColor Red
Remove-Item -Path "$sdaPath\06_GUI" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 06_WUI" -ForegroundColor Red
Remove-Item -Path "$sdaPath\06_WUI" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 07_DASHBOARD" -ForegroundColor Red
Remove-Item -Path "$sdaPath\07_DASHBOARD" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 07_WUI" -ForegroundColor Red
Remove-Item -Path "$sdaPath\07_WUI" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 08_DASHBOARD" -ForegroundColor Red
Remove-Item -Path "$sdaPath\08_DASHBOARD" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 09_MOBILE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\09_MOBILE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 09_SOC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\09_SOC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 10_SECURITY" -ForegroundColor Red
Remove-Item -Path "$sdaPath\10_SECURITY" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 11_INT" -ForegroundColor Red
Remove-Item -Path "$sdaPath\11_INT" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 11_UMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\11_UMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 12_AMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\12_AMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 12_PLUGINS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\12_PLUGINS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 13_AUD" -ForegroundColor Red
Remove-Item -Path "$sdaPath\13_AUD" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 13_CACHE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\13_CACHE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 14_SOC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\14_SOC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 15_DBADC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\15_DBADC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 15_SECURITY" -ForegroundColor Red
Remove-Item -Path "$sdaPath\15_SECURITY" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 16_SDAIS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\16_SDAIS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 16_UMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\16_UMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 17_AMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\17_AMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 17_ANALYTICS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\17_ANALYTICS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 18_AUD" -ForegroundColor Red
Remove-Item -Path "$sdaPath\18_AUD" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 18_SEARCH" -ForegroundColor Red
Remove-Item -Path "$sdaPath\18_SEARCH" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 19_DMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\19_DMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 19_LOG" -ForegroundColor Red
Remove-Item -Path "$sdaPath\19_LOG" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 20_DBADC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\20_DBADC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 20_FMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\20_FMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 21_KMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\21_KMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 21_SDAIS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\21_SDAIS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 22_ANALYTICS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\22_ANALYTICS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 22_RMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\22_RMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 23_EXIM" -ForegroundColor Red
Remove-Item -Path "$sdaPath\23_EXIM" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 23_SEARCH" -ForegroundColor Red
Remove-Item -Path "$sdaPath\23_SEARCH" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 24_DMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\24_DMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 24_WFS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\24_WFS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 25_FMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\25_FMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 25_TASK" -ForegroundColor Red
Remove-Item -Path "$sdaPath\25_TASK" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 26_KMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\26_KMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 26_SCHEDULER" -ForegroundColor Red
Remove-Item -Path "$sdaPath\26_SCHEDULER" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 27_QUEUE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\27_QUEUE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 27_RMS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\27_RMS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 28_EXIM" -ForegroundColor Red
Remove-Item -Path "$sdaPath\28_EXIM" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 29_WFS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\29_WFS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 30_TASK" -ForegroundColor Red
Remove-Item -Path "$sdaPath\30_TASK" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 31_NTS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\31_NTS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 31_SCHEDULER" -ForegroundColor Red
Remove-Item -Path "$sdaPath\31_SCHEDULER" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 32_BRS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\32_BRS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 32_QUEUE" -ForegroundColor Red
Remove-Item -Path "$sdaPath\32_QUEUE" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 33_INT" -ForegroundColor Red
Remove-Item -Path "$sdaPath\33_INT" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 33_MON" -ForegroundColor Red
Remove-Item -Path "$sdaPath\33_MON" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 34_NOC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\34_NOC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 34_PLUGINS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\34_PLUGINS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 35_ROC" -ForegroundColor Red
Remove-Item -Path "$sdaPath\35_ROC" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 36_ADMIN" -ForegroundColor Red
Remove-Item -Path "$sdaPath\36_ADMIN" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 37_DEPLOY" -ForegroundColor Red
Remove-Item -Path "$sdaPath\37_DEPLOY" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 38_TRANSLATION" -ForegroundColor Red
Remove-Item -Path "$sdaPath\38_TRANSLATION" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 39_DEPLOY" -ForegroundColor Red
Remove-Item -Path "$sdaPath\39_DEPLOY" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 39_PAYMENT" -ForegroundColor Red
Remove-Item -Path "$sdaPath\39_PAYMENT" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 40_TESTS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\40_TESTS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 40_TRANSLATION" -ForegroundColor Red
Remove-Item -Path "$sdaPath\40_TRANSLATION" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 41_DOCS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\41_DOCS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 41_PAYMENT" -ForegroundColor Red
Remove-Item -Path "$sdaPath\41_PAYMENT" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 42_SCRIPTS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\42_SCRIPTS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 42_TESTS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\42_TESTS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: 44_SCRIPTS" -ForegroundColor Red
Remove-Item -Path "$sdaPath\44_SCRIPTS" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: BACKUP_20260808_053230" -ForegroundColor Red
Remove-Item -Path "$sdaPath\BACKUP_20260808_053230" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: gui" -ForegroundColor Red
Remove-Item -Path "$sdaPath\gui" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: reports" -ForegroundColor Red
Remove-Item -Path "$sdaPath\reports" -Recurse -Force -ErrorAction SilentlyContinueWrite-Host "🗑️ Deleting: uploads" -ForegroundColor Red
Remove-Item -Path "$sdaPath\uploads" -Recurse -Force -ErrorAction SilentlyContinue
# 3. Rename foldersWrite-Host "🔄 Renaming: 10_01_APP → 01_APP" -ForegroundColor Yellow
if (Test-Path "$sdaPath\01_APP") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_01_APP" -NewName "01_APP" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_02_API → 02_API" -ForegroundColor Yellow
if (Test-Path "$sdaPath\02_API") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_02_API" -NewName "02_API" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_03_AUTH → 03_AUTH" -ForegroundColor Yellow
if (Test-Path "$sdaPath\03_AUTH") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_03_AUTH" -NewName "03_AUTH" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_04_USER → 04_USER" -ForegroundColor Yellow
if (Test-Path "$sdaPath\04_USER") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_04_USER" -NewName "04_USER" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_05_ORDER → 05_ORDER" -ForegroundColor Yellow
if (Test-Path "$sdaPath\05_ORDER") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_05_ORDER" -NewName "05_ORDER" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_06_PAYMENT → 06_PAYMENT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\06_PAYMENT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_06_PAYMENT" -NewName "06_PAYMENT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_07_INVENTORY → 07_INVENTORY" -ForegroundColor Yellow
if (Test-Path "$sdaPath\07_INVENTORY") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_07_INVENTORY" -NewName "07_INVENTORY" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_08_MOBILE → 08_MOBILE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\08_MOBILE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_08_MOBILE" -NewName "08_MOBILE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_09_SHIPPING → 09_SHIPPING" -ForegroundColor Yellow
if (Test-Path "$sdaPath\09_SHIPPING") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_09_SHIPPING" -NewName "09_SHIPPING" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_10_HUB → 10_HUB" -ForegroundColor Yellow
if (Test-Path "$sdaPath\10_HUB") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_10_HUB" -NewName "10_HUB" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_11_NOTIFICATION → 11_NOTIFICATION" -ForegroundColor Yellow
if (Test-Path "$sdaPath\11_NOTIFICATION") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_11_NOTIFICATION" -NewName "11_NOTIFICATION" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_12_ANALYTICS → 12_ANALYTICS" -ForegroundColor Yellow
if (Test-Path "$sdaPath\12_ANALYTICS") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_12_ANALYTICS" -NewName "12_ANALYTICS" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_13_REPORT → 13_REPORT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\13_REPORT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_13_REPORT" -NewName "13_REPORT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_14_LOG → 14_LOG" -ForegroundColor Yellow
if (Test-Path "$sdaPath\14_LOG") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_14_LOG" -NewName "14_LOG" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_15_AUDIT → 15_AUDIT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\15_AUDIT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_15_AUDIT" -NewName "15_AUDIT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_16_CONFIG → 16_CONFIG" -ForegroundColor Yellow
if (Test-Path "$sdaPath\16_CONFIG") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_16_CONFIG" -NewName "16_CONFIG" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_17_SCHEDULER → 17_SCHEDULER" -ForegroundColor Yellow
if (Test-Path "$sdaPath\17_SCHEDULER") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_17_SCHEDULER" -NewName "17_SCHEDULER" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_18_QUEUE → 18_QUEUE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\18_QUEUE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_18_QUEUE" -NewName "18_QUEUE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_19_SESSION → 19_SESSION" -ForegroundColor Yellow
if (Test-Path "$sdaPath\19_SESSION") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_19_SESSION" -NewName "19_SESSION" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_20_FILE → 20_FILE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\20_FILE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_20_FILE" -NewName "20_FILE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_21_MEDIA → 21_MEDIA" -ForegroundColor Yellow
if (Test-Path "$sdaPath\21_MEDIA") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_21_MEDIA" -NewName "21_MEDIA" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_22_TEMPLATE → 22_TEMPLATE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\22_TEMPLATE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_22_TEMPLATE" -NewName "22_TEMPLATE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_23_WORKFLOW → 23_WORKFLOW" -ForegroundColor Yellow
if (Test-Path "$sdaPath\23_WORKFLOW") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_23_WORKFLOW" -NewName "23_WORKFLOW" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_24_RULE → 24_RULE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\24_RULE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_24_RULE" -NewName "24_RULE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_25_PERMISSION → 25_PERMISSION" -ForegroundColor Yellow
if (Test-Path "$sdaPath\25_PERMISSION") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_25_PERMISSION" -NewName "25_PERMISSION" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_26_ROLE → 26_ROLE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\26_ROLE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_26_ROLE" -NewName "26_ROLE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_27_ORG → 27_ORG" -ForegroundColor Yellow
if (Test-Path "$sdaPath\27_ORG") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_27_ORG" -NewName "27_ORG" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_28_MON → 28_MON" -ForegroundColor Yellow
if (Test-Path "$sdaPath\28_MON") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_28_MON" -NewName "28_MON" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_29_NOC → 29_NOC" -ForegroundColor Yellow
if (Test-Path "$sdaPath\29_NOC") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_29_NOC" -NewName "29_NOC" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_30_ROC → 30_ROC" -ForegroundColor Yellow
if (Test-Path "$sdaPath\30_ROC") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_30_ROC" -NewName "30_ROC" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_31_TEAM → 31_TEAM" -ForegroundColor Yellow
if (Test-Path "$sdaPath\31_TEAM") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_31_TEAM" -NewName "31_TEAM" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_32_PROJECT → 32_PROJECT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\32_PROJECT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_32_PROJECT" -NewName "32_PROJECT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_33_TASK → 33_TASK" -ForegroundColor Yellow
if (Test-Path "$sdaPath\33_TASK") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_33_TASK" -NewName "33_TASK" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_34_COMMENT → 34_COMMENT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\34_COMMENT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_34_COMMENT" -NewName "34_COMMENT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_35_CACHE → 35_CACHE" -ForegroundColor Yellow
if (Test-Path "$sdaPath\35_CACHE") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_35_CACHE" -NewName "35_CACHE" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_36_NTS → 36_NTS" -ForegroundColor Yellow
if (Test-Path "$sdaPath\36_NTS") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_36_NTS" -NewName "36_NTS" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_37_BRS → 37_BRS" -ForegroundColor Yellow
if (Test-Path "$sdaPath\37_BRS") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_37_BRS" -NewName "37_BRS" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_38_ADMIN → 38_ADMIN" -ForegroundColor Yellow
if (Test-Path "$sdaPath\38_ADMIN") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_38_ADMIN" -NewName "38_ADMIN" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_39_ATTACHMENT → 39_ATTACHMENT" -ForegroundColor Yellow
if (Test-Path "$sdaPath\39_ATTACHMENT") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_39_ATTACHMENT" -NewName "39_ATTACHMENT" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_40_HISTORY → 40_HISTORY" -ForegroundColor Yellow
if (Test-Path "$sdaPath\40_HISTORY") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_40_HISTORY" -NewName "40_HISTORY" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_41_BACKUP → 41_BACKUP" -ForegroundColor Yellow
if (Test-Path "$sdaPath\41_BACKUP") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_41_BACKUP" -NewName "41_BACKUP" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_42_RECOVERY → 42_RECOVERY" -ForegroundColor Yellow
if (Test-Path "$sdaPath\42_RECOVERY") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_42_RECOVERY" -NewName "42_RECOVERY" -ErrorAction SilentlyContinue
}Write-Host "🔄 Renaming: 10_43_DOCS → 43_DOCS" -ForegroundColor Yellow
if (Test-Path "$sdaPath\43_DOCS") {
    Write-Host "   ⚠️ Target exists, skipping..." -ForegroundColor Red
} else {
    Rename-Item -Path "$sdaPath\10_43_DOCS" -NewName "43_DOCS" -ErrorAction SilentlyContinue
}
Write-Host ""
Write-Host "✅ CLEANUP COMPLETE!" -ForegroundColor Green
Write-Host ""
Write-Host "📁 Final structure:" -ForegroundColor Yellow
Get-ChildItem -Path $sdaPath -Directory | Sort-Object Name | ForEach-Object { 
    Write-Host "   - $(.Name)" -ForegroundColor Gray 
}
