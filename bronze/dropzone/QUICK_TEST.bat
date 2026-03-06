@echo off
echo ============================================================
echo Creating Test Files for Bronze Tier Demo
echo ============================================================
echo.

echo Creating test-small-invoice.txt ($50 - should auto-approve)...
echo Invoice #TEST-001 > test-small-invoice.txt
echo Date: 2026-03-07 >> test-small-invoice.txt
echo Client: Small Client >> test-small-invoice.txt
echo Amount: $50.00 >> test-small-invoice.txt
echo Services: Testing (1 hour @ $50/hr) >> test-small-invoice.txt
echo.

timeout /t 2 /nobreak >nul

echo Creating test-medium-invoice.txt ($750 - should request approval)...
echo Invoice #TEST-002 > test-medium-invoice.txt
echo Date: 2026-03-07 >> test-medium-invoice.txt
echo Client: Medium Client >> test-medium-invoice.txt
echo Amount: $750.00 >> test-medium-invoice.txt
echo Services: Consulting (5 hours @ $150/hr) >> test-medium-invoice.txt
echo.

timeout /t 2 /nobreak >nul

echo Creating test-large-invoice.txt ($1,200 - should request approval)...
echo Invoice #TEST-003 > test-large-invoice.txt
echo Date: 2026-03-07 >> test-large-invoice.txt
echo Client: Large Client >> test-large-invoice.txt
echo Amount: $1,200.00 >> test-large-invoice.txt
echo Services: Development (8 hours @ $150/hr) >> test-large-invoice.txt
echo.

echo ============================================================
echo Test files created!
echo ============================================================
echo.
echo Next steps:
echo 1. Check Obsidian vault/Needs_Action/ (files should appear in 5 seconds)
echo 2. Run: claude "/ai-employee.check"
echo 3. Review results in Obsidian
echo.
pause
