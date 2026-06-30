Write-Host "====================================================" -ForegroundColor Cyan
Write-Host "         gadget.cart - Start Project Runner         " -ForegroundColor Cyan
Write-Host "====================================================" -ForegroundColor Cyan
Write-Host ""

# 1. Start PostgreSQL 17 if not already active on port 5433
$pgConn = Get-NetTCPConnection -LocalPort 5433 -ErrorAction SilentlyContinue
if ($null -eq $pgConn) {
    Write-Host "[*] Starting PostgreSQL 17 database server on port 5433..." -ForegroundColor Yellow
    Start-Process -FilePath "C:\Program Files\PostgreSQL\17\bin\postgres.exe" -ArgumentList "-D", "C:\Program Files\PostgreSQL\17\data" -WindowStyle Hidden
    Start-Sleep -Seconds 3
} else {
    Write-Host "[+] PostgreSQL 17 is already active on port 5433!" -ForegroundColor Green
}

# 2. Re-run database seeding to ensure tables and 40 items are loaded
Write-Host "[*] Initializing and seeding relational database catalog..." -ForegroundColor Yellow
python init_db.py

# 3. Start FastAPI Backend App
Write-Host "[+] Starting FastAPI backend on http://127.0.0.1:8000..." -ForegroundColor Green
Write-Host "[!] Press Ctrl+C in this terminal to shut down the server." -ForegroundColor Magenta
Write-Host "====================================================" -ForegroundColor Cyan
Write-Host ""

python -m uvicorn app:app --host 127.0.0.1 --port 8000 --reload
