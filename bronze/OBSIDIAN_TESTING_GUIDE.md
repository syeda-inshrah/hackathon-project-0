# Bronze Tier Testing Guide - Using Obsidian

## Overview: How Bronze Tier Works

The Bronze tier has 3 main components working together:

```
┌─────────────────┐
│  1. YOU         │  Drop files in bronze/dropzone/
│  (Human)        │  Review items in Obsidian
└────────┬────────┘  Approve/reject actions
         │
         ▼
┌─────────────────┐
│  2. WATCHER     │  Monitors dropzone folder
│  (Python)       │  Creates action files in vault
└────────┬────────┘  Runs 24/7 in background
         │
         ▼
┌─────────────────┐
│  3. OBSIDIAN    │  Your GUI/Dashboard
│  (Vault)        │  See all files and status
└────────┬────────┘  Read Company Handbook rules
         │
         ▼
┌─────────────────┐
│  4. AGENT       │  Analyzes files
│  SKILLS         │  Makes decisions
│  (Claude Code)  │  Creates plans
└─────────────────┘  Executes actions
```

## Step-by-Step Testing Guide

### STEP 1: Open Vault in Obsidian

**1.1 Launch Obsidian**
- Open Obsidian application
- Click "Open folder as vault"
- Navigate to: `D:\AI-employee\vault`
- Click "Open"

**1.2 What You'll See**
Obsidian will show you a file explorer on the left with these folders:
```
vault/
├── Dashboard.md          ← Your main view
├── Company_Handbook.md   ← Rules and policies
├── Business_Goals.md     ← Objectives
├── Inbox/                ← Entry point (empty for now)
├── Needs_Action/         ← Files waiting to be processed
├── Plans/                ← Execution plans
├── Done/                 ← Completed items
├── Pending_Approval/     ← Items needing YOUR decision
├── Approved/             ← Items you approved
├── Rejected/             ← Items you rejected
└── Logs/                 ← Audit trail
```

**1.3 Open Dashboard**
- Click on `Dashboard.md` in the file list
- This is your main control panel
- You'll see system status, pending actions, recent activity

---

### STEP 2: Start the FileSystemWatcher

**2.1 Open Terminal**
- Open a new terminal/command prompt
- Navigate to bronze directory:
  ```bash
  cd D:\AI-employee\bronze
  ```

**2.2 Start the Watcher**
```bash
python src/orchestrator.py
```

**2.3 What You'll See**
```
============================================================
[BRONZE TIER] Personal AI Employee
============================================================

[STATUS]
  * Vault: D:/AI-employee/vault
  * Dropzone: D:/AI-employee/bronze/dropzone
  * Check interval: 5s
  * Dry run: true
  * Active watchers: 1

[MONITORING]
  * FileSystemWatcher: [RUNNING]

[NEXT STEPS]
  1. Drop files into: D:/AI-employee/bronze/dropzone
  2. Check vault/Needs_Action for new tasks
  3. Run Claude Code to process tasks

[CONTROL] Press Ctrl+C to stop
============================================================
```

**Leave this terminal running!** The watcher needs to stay active to detect files.

---

### STEP 3: Drop a Test File

**3.1 Open Another Terminal**
- Open a second terminal (keep the watcher running in the first)
- Navigate to bronze directory:
  ```bash
  cd D:\AI-employee\bronze
  ```

**3.2 Create a Test Invoice**
```bash
echo "Invoice #001
Date: 2026-03-06
Client: Test Client A
Amount: $750.00

Services rendered:
- Consulting (5 hours @ $150/hr)

Payment terms: Net 30
Due date: 2026-04-05" > dropzone/test-invoice.txt
```

**3.3 What Happens (Automatic)**
Within 5 seconds, the FileSystemWatcher will:
1. Detect the new file
2. Read its contents
3. Calculate file hash
4. Create TWO files in vault/Needs_Action/:
   - `FILE_<timestamp>_test-invoice.txt` (copy of original)
   - `FILE_<timestamp>_test-invoice.md` (metadata file)
5. Move original to `dropzone/_processed/`
6. Log the action to `vault/Logs/<date>.json`

**3.4 Check in Obsidian**
- Go back to Obsidian
- Click on the `Needs_Action/` folder
- You should see the new files appear!
- Click on the `.md` file to see the metadata

**Example of what you'll see:**
```markdown
---
type: file_drop
created: 2026-03-06T10:30:00
status: pending
watcher: FileSystemWatcher
original_name: test-invoice.txt
file_size: 252
file_extension: .txt
file_type: Text File
priority: P3
---

## File Dropped for Processing

**Original Name**: test-invoice.txt
**Size**: 252 B
**Type**: Text File
**Received**: 2026-03-06 10:30:00

## Suggested Actions
- [ ] Analyze file content
- [ ] Determine appropriate action
- [ ] Log processing result
- [ ] Move to /Done when complete
```

---

### STEP 4: Process with Agent Skills

**4.1 Open Third Terminal (or use the second one)**
```bash
cd D:\AI-employee
```

**4.2 Run the Agent Skill**
```bash
claude "/ai-employee.check"
```

**4.3 What the Agent Skill Does**
The skill will:
1. Read `Company_Handbook.md` to understand rules
2. Scan `Needs_Action/` folder for pending files
3. Read the invoice file content
4. Analyze: Amount is $750 (above $500 threshold)
5. Decision: Requires approval (per Company Handbook)
6. Create approval request in `Pending_Approval/`
7. Update `Dashboard.md`
8. Generate report

**4.4 What You'll See in Terminal**
```
[BRONZE TIER] Personal AI Employee Status
==========================================
Last Check: 2026-03-06 10:35:00

Vault Status:
✓ FileSystemWatcher: Running
✓ Vault Structure: OK
✓ Dashboard: Updated

Work Processed:
- Needs_Action: 1 file processed
  → FILE_20260306_103000_test-invoice.md

Decisions Made:
- Amount: $750 exceeds $500 threshold
- Action: Request approval
- Created: APPROVAL_20260306_103000_payment.md

Pending Your Attention:
⚠ Pending_Approval: 1 item needs review
  → APPROVAL_20260306_103000_payment.md ($750 payment)

Next Steps:
1. Review items in /Pending_Approval in Obsidian
2. Move approved items to /Approved folder
3. Run /ai-employee.check again to execute
```

---

### STEP 5: Review in Obsidian (Human-in-the-Loop)

**5.1 Go to Obsidian**
- Click on `Pending_Approval/` folder
- You'll see: `APPROVAL_20260306_103000_payment.md`
- Click to open it

**5.2 What You'll See**
```markdown
---
type: approval_request
created: 2026-03-06T10:35:00
status: pending_approval
priority: high
amount: $750.00
---

# Approval Request: Payment

## Summary
Payment of $750.00 to Test Client A for invoice #001

## Details
- **Client**: Test Client A
- **Amount**: $750.00
- **Invoice**: #001
- **Services**: Consulting (5 hours @ $150/hr)
- **Due Date**: 2026-04-05

## Risk Assessment
- **Financial Risk**: Medium (amount > $500 threshold)
- **Reputational Risk**: Low (existing client)
- **Compliance**: OK (within payment terms)

## Recommendation
Approve payment. Client is known, amount matches services rendered.

## Your Decision
- [ ] APPROVE - Move this file to /Approved folder
- [ ] REJECT - Move this file to /Rejected folder
- [ ] DEFER - Leave in /Pending_Approval for later

## Notes
Add any notes here before approving/rejecting...
```

**5.3 Make Your Decision**

**Option A: Approve**
- In Obsidian, right-click the file
- Select "Move file to another folder"
- Choose `Approved/`
- The file moves to Approved folder

**Option B: Reject**
- Right-click the file
- Select "Move file to another folder"
- Choose `Rejected/`
- The file moves to Rejected folder

**Option C: Defer**
- Leave it in `Pending_Approval/`
- You can review it later

---

### STEP 6: Execute Approved Action

**6.1 After Approving (moving to Approved/)**
Run the Agent Skill again:
```bash
claude "/ai-employee.check"
```

**6.2 What Happens**
The skill will:
1. Scan `Approved/` folder
2. Find the approved payment request
3. Execute the action (Bronze tier: manual execution)
4. Provide payment instructions
5. Log the action
6. Move file to `Done/`
7. Update Dashboard

**6.3 What You'll See**
```
[BRONZE TIER] Action Execution Report
======================================
Action ID: ACTION_20260306_103500
Type: Financial (Payment)
Mode: Manual (Bronze tier)

Execution Summary:
✓ Validated approval
✓ Checked prerequisites
✓ Generated payment instructions
✓ Logged action
✓ Updated Dashboard

Manual Steps Required:
1. Log into your bank account
2. Process payment: $750.00 to Test Client A
3. Reference: Invoice #001
4. Mark as complete in Dashboard

Status: Awaiting Manual Completion
Next: Update Dashboard when payment confirmed
```

**6.4 Check Obsidian**
- Go to `Done/` folder
- You'll see the completed file there
- Go to `Dashboard.md`
- You'll see updated status with the completed action

---

### STEP 7: View Audit Trail

**7.1 Check Logs in Obsidian**
- Click on `Logs/` folder
- Open today's log file: `2026-03-06.json`
- You'll see complete audit trail:

```json
[
  {
    "timestamp": "2026-03-06T10:30:00Z",
    "action": "file_detected",
    "watcher": "FileSystemWatcher",
    "file": "test-invoice.txt",
    "status": "success"
  },
  {
    "timestamp": "2026-03-06T10:35:00Z",
    "action": "process_file",
    "decision": "request_approval",
    "reason": "Amount $750 exceeds $500 threshold",
    "status": "success"
  },
  {
    "timestamp": "2026-03-06T10:40:00Z",
    "action": "execute_action",
    "type": "payment",
    "amount": "$750.00",
    "mode": "manual",
    "status": "completed"
  }
]
```

---

## Complete Workflow Summary

```
YOU                    WATCHER              OBSIDIAN             AGENT SKILLS
│                      │                    │                    │
│ Drop file            │                    │                    │
│ in dropzone/         │                    │                    │
├──────────────────────>│                    │                    │
│                      │ Detect file        │                    │
│                      │ Create action      │                    │
│                      ├───────────────────>│                    │
│                      │                    │ File appears in    │
│                      │                    │ Needs_Action/      │
│                      │                    │                    │
│ Run /ai-employee.check                    │                    │
├───────────────────────────────────────────────────────────────>│
│                      │                    │                    │ Read rules
│                      │                    │                    │ Analyze file
│                      │                    │                    │ Make decision
│                      │                    │<───────────────────┤
│                      │                    │ Create approval    │
│                      │                    │ in Pending_Approval│
│                      │                    │                    │
│ Review in Obsidian   │                    │                    │
│<───────────────────────────────────────────┤                    │
│ Move to Approved/    │                    │                    │
├───────────────────────────────────────────>│                    │
│                      │                    │                    │
│ Run /ai-employee.check again              │                    │
├───────────────────────────────────────────────────────────────>│
│                      │                    │                    │ Execute action
│                      │                    │<───────────────────┤ Log result
│                      │                    │ Move to Done/      │
│                      │                    │ Update Dashboard   │
│<───────────────────────────────────────────┤                    │
│ See results          │                    │                    │
```

---

## Key Points to Understand

### 1. Obsidian is Your GUI
- You see everything in Obsidian
- All files, folders, status updates
- It's your "control panel"

### 2. FileSystemWatcher is Automatic
- Runs in background
- You don't interact with it directly
- Just drop files and it detects them

### 3. Agent Skills are Your AI Brain
- You invoke them with `/ai-employee.check`
- They read the vault, make decisions
- They write results back to vault

### 4. You're Always in Control
- High-risk actions need YOUR approval
- You move files between folders in Obsidian
- You can override any decision

### 5. Everything is Logged
- Complete audit trail in Logs/
- Dashboard shows real-time status
- Nothing happens without a record

---

## Common Questions

**Q: Do I need to keep the watcher running all the time?**
A: For Bronze tier, yes. In Silver tier, you can schedule it with cron/Task Scheduler.

**Q: Can I process files without the watcher?**
A: Yes! You can manually create files in Needs_Action/ and run the Agent Skill.

**Q: What if I want to skip approval?**
A: Edit Company_Handbook.md to change the $500 threshold or add auto-approve rules.

**Q: How do I know what the Agent Skill decided?**
A: Check Dashboard.md or the Logs/ folder for complete details.

**Q: Can I test without real payments?**
A: Yes! Bronze tier is manual execution only. You get instructions but don't execute.

---

## Next Steps

1. **Test the workflow** with the steps above
2. **Try different scenarios**:
   - Small invoice ($200) - should auto-approve
   - Large invoice ($1500) - should request approval
   - Different file types (PDF, CSV, etc.)
3. **Customize rules** in Company_Handbook.md
4. **Review Dashboard** regularly
5. **Check Logs** to understand decisions

---

**Need Help?**
- Read: bronze/README.md
- Read: bronze/AGENT_SKILLS_GUIDE.md
- Check: vault/Dashboard.md for status
- Review: vault/Logs/ for audit trail
