# How to Run the FileSystemWatcher

## Quick Start

### Option 1: Use the Batch File (Easiest)
```bash
# Just double-click this file in File Explorer:
D:\AI-employee\START_WATCHER.bat

# Or from terminal:
cd D:\AI-employee
START_WATCHER.bat
```

### Option 2: Run Python Directly
```bash
# From bronze directory:
cd D:\AI-employee\bronze
python src/orchestrator.py

# Or from project root:
cd D:\AI-employee
python bronze/src/orchestrator.py
```

## What You'll See

When the watcher starts, you'll see:
```
============================================================
[BRONZE TIER] Personal AI Employee
============================================================

[STATUS]
  * Vault: D:/AI-employee/vault
  * Dropzone: D:/AI-employee/bronze/dropzone
  * Check interval: 5s
  * Dry run: True
  * Active watchers: 1

[MONITORING]
  * FileSystemWatcher: [RUNNING]

[NEXT STEPS]
  1. Drop files into: D:/AI-employee/bronze/dropzone
  2. Check vault/Needs_Action for new tasks
  3. Run Claude Code to process tasks

[CONTROL] Press Ctrl+C to stop
============================================================

2026-03-07 00:10:00 - FileSystemWatcher - INFO - Monitoring dropzone...
2026-03-07 00:10:05 - FileSystemWatcher - INFO - Checking for new files...
```

The watcher will check every 5 seconds for new files.

## Test the Workflow

### Step 1: Start the Watcher
Open a terminal and run:
```bash
cd D:\AI-employee\bronze
python src/orchestrator.py
```

Leave this terminal open and running.

### Step 2: Drop a Test File
Open a SECOND terminal and create a test file:

**Test 1: Small Invoice (Should Auto-Approve)**
```bash
cd D:\AI-employee\bronze\dropzone
echo "Invoice #TEST-001
Date: 2026-03-07
Client: Test Client
Amount: $50.00
Services: Testing (1 hour @ $50/hr)" > test-small-invoice.txt
```

**Test 2: Large Invoice (Should Request Approval)**
```bash
cd D:\AI-employee\bronze\dropzone
echo "Invoice #TEST-002
Date: 2026-03-07
Client: Big Client
Amount: $1,200.00
Services: Development (8 hours @ $150/hr)" > test-large-invoice.txt
```

### Step 3: Watch the Watcher
In the first terminal (where watcher is running), you'll see:
```
2026-03-07 00:10:10 - FileSystemWatcher - INFO - Found 1 new items
2026-03-07 00:10:10 - FileSystemWatcher - INFO - Processing: test-small-invoice.txt
2026-03-07 00:10:10 - FileSystemWatcher - INFO - Created action file: FILE_20260307_001010_test-small-invoice.md
2026-03-07 00:10:10 - FileSystemWatcher - INFO - Moved to archive: dropzone/_processed/
```

### Step 4: Check Obsidian
1. Open Obsidian (if not already open)
2. Go to vault/Needs_Action/
3. You should see new files appear within 5 seconds!
   - FILE_20260307_001010_test-small-invoice.md
   - FILE_20260307_001010_test-small-invoice.txt

### Step 5: Process with Agent Skills
Open a THIRD terminal:
```bash
cd D:\AI-employee
claude "/ai-employee.check"
```

The Agent will:
- Analyze the $50 invoice → Auto-approve (< $100)
- Analyze the $1,200 invoice → Request approval (> $100)

### Step 6: Review in Obsidian
- Check vault/Done/ for auto-approved items
- Check vault/Pending_Approval/ for items needing your decision

## Stopping the Watcher

Press `Ctrl+C` in the terminal where the watcher is running.

You'll see:
```
^C
2026-03-07 00:15:00 - Orchestrator - INFO - Received signal 2, shutting down...
2026-03-07 00:15:00 - Orchestrator - INFO - Stopping all watchers...
2026-03-07 00:15:00 - Orchestrator - INFO - Orchestrator stopped
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'watchdog'"
```bash
cd D:\AI-employee\bronze
pip install -r requirements.txt
```

### "FileNotFoundError: vault not found"
Make sure you're running from the correct directory:
```bash
cd D:\AI-employee\bronze
python src/orchestrator.py
```

### Files not appearing in Obsidian
1. Check the watcher is running (terminal should show "Monitoring...")
2. Wait 5 seconds after dropping file
3. Refresh Obsidian (Ctrl+R)
4. Check vault/Needs_Action/ folder

### Watcher not detecting files
1. Make sure files are in: D:\AI-employee\bronze\dropzone\
2. Check the watcher terminal for errors
3. Verify vault path in .env file

## Complete Test Scenario

Here's a complete test you can run:

```bash
# Terminal 1: Start watcher
cd D:\AI-employee\bronze
python src/orchestrator.py

# Terminal 2: Drop test files
cd D:\AI-employee\bronze\dropzone
echo "Test invoice: $250" > test1.txt
# Wait 5 seconds
echo "Test invoice: $750" > test2.txt
# Wait 5 seconds
echo "Test invoice: $1500" > test3.txt

# Terminal 3: Process with Agent Skills
cd D:\AI-employee
claude "/ai-employee.check"

# Then check Obsidian:
# - vault/Done/ should have test1.txt (auto-approved)
# - vault/Pending_Approval/ should have test2.txt and test3.txt
```

## For Demo Video

When recording your demo:
1. Start watcher in one terminal
2. Show it monitoring
3. Drop a file in another terminal
4. Switch to Obsidian
5. Show file appear within 5 seconds
6. Run Agent Skills
7. Show approval workflow

This demonstrates the complete Bronze tier workflow!
