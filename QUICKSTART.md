# Quick Start Guide - Bronze Tier

This guide will help you test your Personal AI Employee setup in 5 minutes.

## Step 1: Verify Setup

```bash
python src/verify_setup.py
```

You should see: `[SUCCESS] Bronze tier setup is complete!`

## Step 2: Test the File System Watcher

Open two terminal windows:

**Terminal 1 - Start the Watcher:**
```bash
cd D:\AI-employee
python src/orchestrator.py
```

You should see:
```
Personal AI Employee - Bronze Tier
Status:
  • Vault: D:\AI-employee\vault
  • Dropzone: D:\AI-employee\dropzone
  • Check interval: 5s
  • Dry run: True
  • Active watchers: 1

Monitoring:
  • FileSystemWatcher: [PASS] Running
```

**Terminal 2 - Drop a Test File:**
```bash
# Create a test file
echo "This is a test invoice for Client A" > dropzone/test-invoice.txt

# Wait 5 seconds, then check the vault
ls vault/Needs_Action/
```

You should see two new files:
- `FILE_<timestamp>_test-invoice.txt` (the copied file)
- `FILE_<timestamp>_test-invoice.md` (the metadata)

## Step 3: View the Action File

```bash
cat vault/Needs_Action/FILE_*.md
```

You should see structured metadata with:
- File type classification
- Suggested actions
- Processing instructions

## Step 4: Open in Obsidian

1. Open Obsidian
2. Click "Open folder as vault"
3. Select `D:\AI-employee\vault`
4. Open `Dashboard.md` to see the system status
5. Navigate to `Needs_Action` folder to see the test file

## Step 5: Process with Claude Code

```bash
cd vault
claude "Check /Needs_Action and tell me what files need processing"
```

Claude Code will:
1. Read the action file
2. Analyze the file type
3. Suggest next steps based on Company_Handbook.md

## Troubleshooting

### Watcher not detecting files
- Check the dropzone path in output
- Ensure check_interval is reasonable (5s default)
- Look for errors in `orchestrator.log`

### Files not appearing in vault
- Check `vault/Logs/<date>.json` for errors
- Verify permissions on vault directory
- Ensure dry_run is set correctly

### Claude Code can't read vault
- Ensure you're in the vault directory: `cd vault`
- Or use: `claude --cwd D:/AI-employee/vault`

## Next Steps (Silver Tier)

Once Bronze tier is working:
1. Implement Gmail watcher
2. Implement WhatsApp watcher
3. Create email MCP server
4. Add human-in-the-loop approval workflow
5. Set up scheduling (cron/Task Scheduler)

## Dry Run Mode

By default, the system runs in dry run mode (logs actions without executing).

To disable dry run:
1. Copy `.env.example` to `.env`
2. Set `DRY_RUN=false`
3. Restart the orchestrator

**Warning**: Only disable dry run after thorough testing!

## Monitoring

Check logs:
```bash
# Orchestrator log
tail -f orchestrator.log

# Watcher logs
tail -f vault/Logs/FileSystemWatcher.log

# Daily action log
cat vault/Logs/<YYYY-MM-DD>.json
```

## Clean Up Test Files

```bash
# Remove test files
rm dropzone/test-invoice.txt
rm vault/Needs_Action/FILE_*
```

---

**Congratulations!** Your Bronze tier Personal AI Employee is working.
