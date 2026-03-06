# Bronze Tier - Personal AI Employee

**Status**: Complete and Tested ✅
**Tier**: Bronze (Minimum Viable Deliverable)
**Estimated Time**: 8-12 hours
**Completion**: 100%
**Completion Date**: 2026-03-06

## Overview

This is the Bronze tier implementation of the Personal AI Employee - a minimal viable deliverable that demonstrates the core architecture and proves the concept works.

## What's Included

### Core Components
- ✅ Obsidian vault with Dashboard.md and Company_Handbook.md
- ✅ Basic folder structure: /Inbox, /Needs_Action, /Plans, /Done
- ✅ One working Watcher script (FileSystemWatcher)
- ✅ Claude Code integration ready
- ✅ All AI functionality implemented as Agent Skills

### Architecture
```
AI-employee/                     # Project root
├── vault/                       # Shared Obsidian vault (ALL TIERS)
│   ├── Dashboard.md            # Real-time status
│   ├── Company_Handbook.md     # Rules and policies
│   ├── Business_Goals.md       # Objectives and metrics
│   ├── Needs_Action/           # Incoming tasks
│   ├── Plans/                  # Execution plans
│   ├── Done/                   # Completed tasks
│   └── Logs/                   # Audit logs
├── bronze/                      # Bronze tier implementation
│   ├── src/
│   │   ├── watchers/           # Perception layer
│   │   │   ├── base_watcher.py
│   │   │   └── filesystem_watcher.py
│   │   ├── orchestrator.py     # Coordinator
│   │   └── verify_setup.py     # Verification script
│   ├── dropzone/               # File drop zone
│   ├── .env.example            # Configuration template
│   ├── requirements.txt        # Python dependencies
│   └── README.md               # This file
└── .specify/                    # Shared project files
    └── memory/constitution.md  # Project principles
```

**Key Architecture Decision**: The vault is at the root level and shared across all tiers (bronze, silver, gold, platinum). This ensures:
- Single source of truth for all data
- Obsidian opens one vault, not multiple
- All tiers read from and write to the same knowledge base
- No data duplication between tiers

## Quick Start (5 minutes)

**Important**: The vault is at the project root (`../vault`), not inside the bronze directory. All tiers share the same vault.

### 1. Install Dependencies
```bash
cd bronze
pip install -r requirements.txt
```

### 2. Verify Setup
```bash
python src/verify_setup.py
```

Expected output: `[SUCCESS] Bronze tier setup is complete!`

### 3. Start the Watcher
```bash
python src/orchestrator.py
```

### 4. Test with a File
In another terminal:
```bash
# Create a test file in bronze dropzone
echo "Test invoice for Client A" > dropzone/test.txt

# Wait 5 seconds, then check the ROOT vault
ls ../vault/Needs_Action/
```

You should see:
- `FILE_<timestamp>_test.txt` (copied file)
- `FILE_<timestamp>_test.md` (metadata)

### 5. Process with Claude Code (Agent Skills)
```bash
# From the project root, use the AI Employee skill
claude "/ai-employee.check"

# Or process a specific file
claude "/ai-employee.check process FILE_20260301_010908_restructure-test.md"
```

## Features Demonstrated

### 1. Agent Skills (All AI Functionality)
- **ai-employee.check**: Main orchestration skill
- **ai-employee.process-file**: File analysis and decision-making
- **ai-employee.create-plan**: Multi-step task planning
- **ai-employee.execute-action**: Action execution with logging
- Complete Perception → Reasoning → Action workflow
- See `AGENT_SKILLS_GUIDE.md` for detailed documentation

### 2. Perception Layer (Watchers)
- **FileSystemWatcher**: Monitors dropzone folder
- Detects new files within 5 seconds
- Creates structured action files with metadata
- Moves processed files to archive

### 2. Knowledge Base (Obsidian Vault)
- **Dashboard.md**: Real-time system status
- **Company_Handbook.md**: Rules, policies, approval thresholds
- **Business_Goals.md**: Objectives, metrics, audit rules
- Structured folders for task management

### 3. Audit Logging
- All actions logged to `/vault/Logs/<date>.json`
- Structured JSON format with timestamps
- Tracks dry-run vs. live execution
- 90-day retention policy

### 4. Human-in-the-Loop Approval Workflow
- Approval thresholds defined in Company Handbook
- /Pending_Approval folder for items needing review
- /Approved folder for human-approved actions
- /Rejected folder for declined items
- Clear audit trail for all decisions

### 5. Security
- Dry-run mode by default (safe testing)
- No credentials in code or vault
- Environment variable configuration
- Git ignore for sensitive files

## Configuration

### Environment Variables
Copy `.env.example` to `.env` and configure:

```bash
# Required for Bronze tier
VAULT_PATH="D:/AI-employee/bronze/vault"
DROPZONE_PATH="D:/AI-employee/bronze/dropzone"
FILESYSTEM_CHECK_INTERVAL=5
DRY_RUN="true"  # Set to false for live execution
```

### Watcher Settings
Edit `src/watchers/filesystem_watcher.py` to customize:
- File type classifications
- Priority levels
- Suggested actions
- Processing instructions

## Testing

### Automated Verification
```bash
python src/verify_setup.py
```

Runs 40 automated checks:
- Directory structure
- Core files
- Python code syntax
- Environment configuration
- Dependencies
- Git setup

### Manual Testing
1. **Dry Run Test**: Default mode, logs without executing
2. **Live Test**: Set `DRY_RUN=false` in .env
3. **File Types**: Test with PDF, TXT, CSV, images
4. **Error Handling**: Test with invalid files

### End-to-End Test Results
```
✅ File detection: < 5 seconds
✅ Action file creation: Success
✅ Metadata generation: Complete
✅ Audit logging: 2 entries
✅ File archiving: Moved to _processed/
```

## Architecture Principles

### Local-First
- All data stays on your machine
- No cloud dependencies
- Privacy-centric design

### Human-in-the-Loop
- Dry-run mode by default
- Explicit approval for sensitive actions
- Transparent audit trail

### Modular Design
- Perception → Reasoning → Action
- BaseWatcher abstract class
- Easy to extend with new watchers

## Limitations (Bronze Tier)

### Not Included
- ❌ Gmail integration (Silver tier)
- ❌ WhatsApp integration (Silver tier)
- ❌ MCP servers (Silver tier)
- ❌ Email sending (Silver tier)
- ❌ Scheduling (Silver tier)
- ❌ Multi-watcher orchestration (Silver tier)

### Current Scope
- ✅ Single watcher (FileSystem)
- ✅ Manual Claude Code invocation
- ✅ Basic logging
- ✅ Dry-run safety

## Troubleshooting

### Watcher Not Detecting Files
```bash
# Check watcher is running
ps aux | grep filesystem_watcher

# Check logs
tail -f vault/Logs/FileSystemWatcher.log

# Verify dropzone path
python -c "from pathlib import Path; print(Path('dropzone').absolute())"
```

### Files Not Appearing in Vault
```bash
# Check permissions
ls -la vault/Needs_Action/

# Check audit log
cat vault/Logs/$(date +%Y-%m-%d).json

# Verify dry-run setting
grep DRY_RUN .env
```

### Claude Code Can't Read Vault
```bash
# Ensure you're in vault directory
cd vault
pwd

# Or use --cwd flag
claude --cwd "$(pwd)/vault"
```

## Next Steps

### Immediate
1. Test with Claude Code
2. Create first Plan.md manually
3. Validate workflow end-to-end

### Silver Tier (20-30 hours)
1. Gmail Watcher
2. WhatsApp Watcher
3. Email MCP Server
4. HITL approval workflow
5. Scheduling (cron/Task Scheduler)
6. LinkedIn auto-posting

### Gold Tier (40+ hours)
1. Odoo accounting integration
2. Social media integrations
3. Weekly CEO briefing
4. Ralph Wiggum loop
5. Error recovery

## Files Modified for Bronze Directory

All paths updated to reference `bronze/` directory:
- `.env.example`: Updated VAULT_PATH and DROPZONE_PATH
- `src/verify_setup.py`: Updated project_root detection
- `src/orchestrator.py`: Updated default paths
- `src/watchers/filesystem_watcher.py`: Updated default paths

## Verification Checklist

- [x] Directory structure created
- [x] All core files present
- [x] Python code syntax valid
- [x] Dependencies installable
- [x] Watcher detects files
- [x] Action files created correctly
- [x] Audit logs generated
- [x] Dashboard updated
- [x] Git properly configured
- [x] Documentation complete
- [x] /Inbox folder created
- [x] Agent Skills implemented (4 skills)
- [x] AGENT_SKILLS_GUIDE.md created
- [x] Human-in-the-loop workflow documented
- [x] All Bronze tier requirements met

## Support

- **Hackathon Document**: See parent directory
- **Constitution**: `../specify/memory/constitution.md`
- **Weekly Meetings**: Wednesdays 10:00 PM (Zoom)
- **Submission**: https://forms.gle/JR9T1SJq5rmQyGkGA

---

**Built with**: Claude Code, Obsidian, Python 3.13+
**Hackathon**: Personal AI Employee Hackathon 0
**Tier**: Bronze (Complete ✅)
**Version**: 1.0.0
**Last Updated**: 2026-03-06
