# SDA - Sửa cảnh báo bảo mật
$EnvFile = "F:\SOCV3\SDA\.env"
$Content = Get-Content -Path $EnvFile -Raw

# Tạo secret key mới
$NewSecret = -join ((65..90) + (97..122) + (48..57) | Get-Random -Count 50 | ForEach-Object { [char]$_ })

# Thay thế
$Content = $Content -replace 'SECRET_KEY=your-secret-key-change-this-in-production', "SECRET_KEY=$NewSecret"
$Content = $Content -replace 'DEBUG=True', 'DEBUG=False'

# Lưu lại
$Content | Set-Content -Path $EnvFile -Encoding UTF8 -NoNewline

Write-Host "DA SUA SECRET_KEY VA DEBUG MODE" -ForegroundColor Green
