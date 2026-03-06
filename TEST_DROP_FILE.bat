@echo off
cd /d D:\AI-employee\bronze\dropzone
echo Creating test file...
echo Test Invoice > test-%RANDOM%.txt
echo Amount: $350.00 >> test-%RANDOM%.txt
echo.
echo File created! Check Obsidian in 5 seconds...
pause
