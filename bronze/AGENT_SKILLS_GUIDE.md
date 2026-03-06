# Personal AI Employee - Agent Skills Guide

## Overview

The Personal AI Employee uses Claude Code Agent Skills to implement all AI functionality. This fulfills the Bronze tier requirement: "All AI functionality should be implemented as Agent Skills."

## Available Skills

### 1. `/ai-employee.check` - Main Orchestration Skill

**Purpose**: Main entry point that checks the vault for pending work and coordinates all other skills.

**Usage**:
```bash
# Check vault and process all pending items
claude "/ai-employee.check"

# Show status only (no processing)
claude "/ai-employee.check status"

# Process specific file
claude "/ai-employee.check process FILE_20260301_010908_restructure-test.md"
```

**What it does**:
- Scans vault folders for pending work
- Processes items in priority order:
  1. Approved actions (ready to execute)
  2. Pending approvals (needs human review)
  3. New files in /Needs_Action
  4. Active plans ready for execution
- Updates Dashboard with current status
- Generates comprehensive status report

**Example Output**:
```
[BRONZE TIER] Personal AI Employee Status
==========================================
Last Check: 2026-03-06 10:45:00

Work Processed:
- Needs_Action: 2 files processed
- Approved: 1 action executed

Pending Your Attention:
⚠ Pending_Approval: 1 item needs review
```

---

### 2. `/ai-employee.process-file` - File Processing Skill

**Purpose**: Analyzes files from /Needs_Action and determines appropriate actions based on Company Handbook rules.

**Usage**:
```bash
# Usually called by /ai-employee.check, but can be invoked directly
claude "/ai-employee.process-file FILE_20260301_010908_restructure-test.md"
```

**What it does**:
- Reads Company Handbook rules and Business Goals
- Analyzes file content and metadata
- Determines action path:
  - **Auto-Execute**: Low-risk actions (logging, simple tasks)
  - **Create Plan**: Complex multi-step tasks
  - **Request Approval**: High-risk/value actions (payments, sensitive comms)
- Updates Dashboard and logs all decisions

**Decision Logic**:
- Payments > $500 → Request Approval
- Simple emails → Auto-Execute (draft only in Bronze)
- Complex tasks → Create Plan
- Routine logging → Auto-Execute

---

### 3. `/ai-employee.create-plan` - Plan Creation Skill

**Purpose**: Creates detailed execution plans for complex, multi-step tasks.

**Usage**:
```bash
# Usually called by process-file, but can be invoked directly
claude "/ai-employee.create-plan for invoice processing"
```

**What it does**:
- Analyzes task complexity and dependencies
- Creates structured plan in vault/Plans/
- Performs risk assessment for each step
- Identifies approval requirements
- Defines success criteria and rollback plans

**Plan Structure**:
- Objective and context
- Sequential steps with checkboxes
- Risk levels (Low/Medium/High/Critical)
- Approval gates
- Dependencies and timeline
- Rollback procedures

---

### 4. `/ai-employee.execute-action` - Action Execution Skill

**Purpose**: Executes approved actions with full audit logging.

**Usage**:
```bash
# Usually called by /ai-employee.check for approved items
claude "/ai-employee.execute-action ACTION_20260306_104500"
```

**What it does**:
- Validates execution readiness (approval, prerequisites)
- Executes action based on type:
  - **Communication**: Drafts messages (manual send in Bronze)
  - **Financial**: Provides payment instructions (manual in Bronze)
  - **Data**: Processes files automatically
  - **System**: Updates Dashboard, moves files
- Logs all actions to vault/Logs/
- Updates status and moves files to /Done

**Bronze Tier Scope**:
- Most actions are logged but executed manually
- Automated: File processing, logging, Dashboard updates
- Manual: Email sending, payments, social media (requires Silver/Gold tier)

---

## Complete Workflow Example

### Scenario: Processing an Invoice

**Step 1: File Arrives**
```bash
# FileSystemWatcher detects file in bronze/dropzone/
# Creates FILE_20260306_103000_invoice.md in vault/Needs_Action/
```

**Step 2: Run Main Skill**
```bash
claude "/ai-employee.check"
```

**Step 3: Skill Processes File**
- Reads invoice: $1,500 for web development
- Checks Company Handbook: Amount > $500 threshold
- Decision: Request Approval
- Creates: APPROVAL_20260306_103000_payment.md in vault/Pending_Approval/

**Step 4: Human Reviews**
```bash
# User reviews vault/Pending_Approval/APPROVAL_20260306_103000_payment.md
# User moves file to vault/Approved/ (manual approval)
```

**Step 5: Execute Approved Action**
```bash
claude "/ai-employee.check"
# Detects approved item
# Calls execute-action skill
# Provides payment instructions
# Logs action
# Moves to vault/Done/
```

---

## Architecture: Perception → Reasoning → Action

### Perception Layer
- **FileSystemWatcher** (Python): Monitors bronze/dropzone/
- Creates action files in vault/Needs_Action/
- Runs continuously in background

### Reasoning Layer
- **ai-employee.check**: Orchestrates workflow
- **ai-employee.process-file**: Analyzes and decides
- **ai-employee.create-plan**: Plans complex tasks
- Uses Company Handbook rules for decisions

### Action Layer
- **ai-employee.execute-action**: Executes approved actions
- Logs to vault/Logs/ (audit trail)
- Updates vault/Dashboard.md (status)
- Moves files through workflow folders

---

## Folder Structure and Workflow

```
vault/
├── Inbox/              # Entry point (Bronze: not used yet)
├── Needs_Action/       # Files awaiting processing
│   └── FILE_*.md       # Created by FileSystemWatcher
├── Pending_Approval/   # Items needing human decision
│   └── APPROVAL_*.md   # Created by process-file skill
├── Approved/           # Human-approved items
│   └── APPROVAL_*.md   # Moved here by human
├── Plans/              # Execution plans
│   └── PLAN_*.md       # Created by create-plan skill
├── Done/               # Completed items
│   └── FILE_*.md       # Moved here after execution
├── Rejected/           # Rejected items
└── Logs/               # Audit trail
    └── 2026-03-06.json # Daily log files
```

**File Flow**:
1. FileSystemWatcher → Needs_Action/
2. process-file → Pending_Approval/ (if needs approval)
3. Human → Approved/ (manual move)
4. execute-action → Done/ (after execution)

---

## Configuration

### Environment Variables
Skills read configuration from bronze/.env:
```bash
VAULT_PATH="D:/AI-employee/vault"
DRY_RUN="true"  # Set to false for live execution
LOG_LEVEL="INFO"
```

### Company Handbook Rules
Skills follow rules defined in vault/Company_Handbook.md:
- Email response guidelines
- Payment approval thresholds ($500)
- Social media posting rules
- Task prioritization

### Business Goals
Skills align with objectives in vault/Business_Goals.md:
- Revenue targets
- Key metrics
- Active projects
- Audit requirements

---

## Bronze Tier Limitations

### What's Automated
✅ File detection and metadata extraction
✅ File content analysis
✅ Decision-making based on rules
✅ Plan creation
✅ Audit logging
✅ Dashboard updates
✅ File workflow management

### What's Manual (Bronze Tier)
❌ Email sending (requires Silver tier MCP server)
❌ Payment execution (requires Gold tier bank integration)
❌ Social media posting (requires Silver tier integration)
❌ Scheduled execution (requires Silver tier cron/Task Scheduler)

**Bronze tier proves the architecture works with human-in-the-loop for all external actions.**

---

## Silver Tier Preview

In Silver tier, these skills will integrate with MCP servers:
- Email MCP: Auto-send emails
- Calendar MCP: Schedule events
- Browser MCP: Web interactions
- Multiple watchers: Gmail, WhatsApp, LinkedIn

---

## Gold Tier Preview

In Gold tier, these skills will integrate with:
- Odoo MCP: Accounting automation
- Bank API: Payment automation
- Social media APIs: Auto-posting
- Ralph Wiggum loop: Autonomous task completion

---

## Testing the Skills

### Quick Test
```bash
# 1. Start FileSystemWatcher (separate terminal)
cd bronze
python src/orchestrator.py

# 2. Drop a test file
echo "Test invoice: $250" > dropzone/test-invoice.txt

# 3. Wait 5 seconds, then run skill
claude "/ai-employee.check"

# 4. Check results
cat vault/Dashboard.md
ls vault/Done/
```

### Expected Results
- File detected by watcher
- Action file created in Needs_Action/
- Skill processes file
- Decision logged
- File moved to Done/ (if auto-approved) or Pending_Approval/ (if needs approval)
- Dashboard updated

---

## Troubleshooting

### Skill Not Found
```bash
# Verify skills are installed
ls .claude/commands/ | grep ai-employee

# Should show:
# ai-employee.check.md
# ai-employee.create-plan.md
# ai-employee.execute-action.md
# ai-employee.process-file.md
```

### No Files to Process
```bash
# Check if FileSystemWatcher is running
ps aux | grep orchestrator

# Check if files exist
ls vault/Needs_Action/

# Check logs
cat vault/Logs/$(date +%Y-%m-%d).json
```

### Skills Not Processing
```bash
# Check vault path in .env
grep VAULT_PATH bronze/.env

# Verify vault structure
ls -la vault/

# Check Dashboard for errors
cat vault/Dashboard.md
```

---

## Best Practices

### 1. Always Start with /ai-employee.check
This is the main entry point that coordinates everything.

### 2. Review Pending Approvals Regularly
Check vault/Pending_Approval/ for items needing your decision.

### 3. Monitor the Dashboard
vault/Dashboard.md shows real-time status.

### 4. Check Audit Logs
vault/Logs/ contains complete audit trail.

### 5. Use Dry-Run Mode for Testing
Set DRY_RUN=true in .env to simulate actions safely.

---

## Support

- **Documentation**: bronze/README.md
- **Constitution**: .specify/memory/constitution.md
- **Hackathon**: Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md
- **Submission**: https://forms.gle/JR9T1SJq5rmQyGkGA

---

**Built with**: Claude Code Agent Skills, Obsidian, Python 3.13+
**Hackathon**: Personal AI Employee Hackathon 0
**Tier**: Bronze (Complete ✅)
**Version**: 1.0.0
**Last Updated**: 2026-03-06
