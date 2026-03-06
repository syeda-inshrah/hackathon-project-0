# Quick Start: Test Bronze Tier in 5 Minutes

## What You'll Learn
By the end of this guide, you'll understand:
- How files flow through the system
- How to use Obsidian as your control panel
- How Agent Skills make decisions
- How the approval workflow works

---

## STEP 1: Open Obsidian (2 minutes)

### 1.1 Launch Obsidian
1. Open Obsidian application
2. Click **"Open folder as vault"**
3. Navigate to: `D:\AI-employee\vault`
4. Click **"Open"**

### 1.2 Explore the Vault
You'll see folders on the left:
- **Dashboard.md** ← Your main control panel (open this first!)
- **Company_Handbook.md** ← Rules (payments >$500 need approval)
- **Needs_Action/** ← Files waiting to be processed
- **Pending_Approval/** ← Items needing YOUR decision
- **Done/** ← Completed items

**Action**: Click on `Dashboard.md` to see the current status.

---

## STEP 2: See Existing Files (1 minute)

### 2.1 Check What's Already There
In Obsidian, click on the **Needs_Action/** folder.

You should see files like:
- `FILE_20260301_004543_test-invoice.md`
- `FILE_20260301_004543_test-invoice.txt`

These were created by the FileSystemWatcher when you tested earlier.

### 2.2 Open One File
Click on `FILE_20260301_004543_test-invoice.md`

You'll see:
```markdown
---
type: file_drop
status: pending
original_name: test-invoice.txt
file_size: 252
amount: $1,500.00
---

## File Dropped for Processing
...
```

**This is what the watcher creates automatically!**

---

## STEP 3: Process with Agent Skills (2 minutes)

### 3.1 Open Terminal
Open a terminal and navigate to project root:
```bash
cd D:\AI-employee
```

### 3.2 Run the Agent Skill
```bash
claude "/ai-employee.check"
```

### 3.3 What Will Happen
The Agent Skill will:
1. ✓ Read Company_Handbook.md (sees $500 threshold)
2. ✓ Scan Needs_Action/ folder
3. ✓ Find the test-invoice.txt file ($1,500)
4. ✓ Analyze: Amount exceeds $500 threshold
5. ✓ Decision: Requires approval
6. ✓ Create approval request in Pending_Approval/
7. ✓ Update Dashboard.md
8. ✓ Show you a report

### 3.4 Expected Output
```
[BRONZE TIER] Personal AI Employee Status
==========================================

Work Processed:
- Needs_Action: 1 file processed
  → FILE_20260301_004543_test-invoice.md

Decisions Made:
- Invoice amount: $1,500.00
- Threshold: $500.00
- Decision: REQUEST APPROVAL
- Reason: Amount exceeds approval threshold

Actions Taken:
- Created approval request in /Pending_Approval
- Updated Dashboard
- Logged decision

Pending Your Attention:
⚠ Pending_Approval: 1 item needs review
  → Review in Obsidian and move to /Approved or /Rejected

Next Steps:
1. Open Obsidian
2. Go to Pending_Approval/ folder
3. Review the approval request
4. Move to /Approved (to approve) or /Rejected (to reject)
5. Run /ai-employee.check again to execute
```

---

## STEP 4: Review in Obsidian (Human Decision)

### 4.1 Go Back to Obsidian
- Click on **Pending_Approval/** folder
- You'll see a new file: `APPROVAL_<timestamp>_payment.md`
- Click to open it

### 4.2 What You'll See
```markdown
---
type: approval_request
status: pending_approval
amount: $1,500.00
priority: high
---

# Approval Request: Invoice Payment

## Summary
Payment of $1,500.00 for invoice #001

## Details
- Client: Test Client A
- Amount: $1,500.00
- Services: Web development (10 hours @ $150/hr)
- Due Date: 2026-03-31

## Risk Assessment
- Financial Risk: HIGH (amount > $500)
- Requires: Human approval

## Your Decision
Move this file to:
- /Approved → to approve payment
- /Rejected → to reject payment
```

### 4.3 Make Your Decision

**To APPROVE:**
1. Right-click the file in Obsidian
2. Select "Move file to another folder"
3. Choose `Approved/`
4. Done! File moves to Approved folder

**To REJECT:**
1. Right-click the file
2. Select "Move file to another folder"
3. Choose `Rejected/`
4. Done! File moves to Rejected folder

---

## STEP 5: Execute Approved Action

### 5.1 After Approving (if you moved to Approved/)
Go back to terminal and run:
```bash
claude "/ai-employee.check"
```

### 5.2 What Happens
The Agent Skill will:
1. ✓ Scan Approved/ folder
2. ✓ Find your approved payment
3. ✓ Execute the action (Bronze tier: manual instructions)
4. ✓ Log everything
5. ✓ Move file to Done/
6. ✓ Update Dashboard

### 5.3 Expected Output
```
[BRONZE TIER] Action Execution Report
======================================

Approved Action Found:
- Type: Payment
- Amount: $1,500.00
- Client: Test Client A

Execution Mode: MANUAL (Bronze Tier)

Instructions for You:
1. Log into your bank account
2. Create payment: $1,500.00
3. Recipient: Test Client A
4. Reference: Invoice #001
5. Confirm payment in your bank

Status: ✓ Logged and moved to /Done
Next: Check Dashboard for updated status
```

### 5.4 Check Results in Obsidian
- Go to **Done/** folder
- You'll see the completed file there
- Open **Dashboard.md**
- You'll see updated status with completed action

---

## Understanding the Workflow

```
┌──────────────────────────────────────────────────────────────┐
│                    BRONZE TIER WORKFLOW                       │
└──────────────────────────────────────────────────────────────┘

1. FILE ARRIVES
   You: Drop file in bronze/dropzone/
   Watcher: Detects it (< 5 seconds)
   Watcher: Creates files in vault/Needs_Action/
   You: See files appear in Obsidian

2. AGENT ANALYZES
   You: Run claude "/ai-employee.check"
   Agent: Reads Company_Handbook.md rules
   Agent: Analyzes file content
   Agent: Makes decision based on rules

3. DECISION PATHS

   Path A: Low Risk (< $500)
   → Agent: Auto-approve
   → Agent: Execute immediately
   → Agent: Move to Done/
   → You: See result in Dashboard

   Path B: High Risk (> $500)
   → Agent: Request approval
   → Agent: Create file in Pending_Approval/
   → You: Review in Obsidian
   → You: Move to Approved/ or Rejected/
   → You: Run /ai-employee.check again
   → Agent: Execute approved action
   → Agent: Move to Done/

4. AUDIT TRAIL
   Everything logged in vault/Logs/
   Dashboard updated in real-time
   Complete history of all decisions
```

---

## Key Concepts

### 1. Obsidian = Your GUI
- You see everything visually
- Folders = workflow stages
- Moving files = making decisions
- Dashboard = real-time status

### 2. FileSystemWatcher = Automatic Detection
- Runs in background (python src/orchestrator.py)
- Monitors dropzone folder
- Creates action files in vault
- You don't interact with it directly

### 3. Agent Skills = AI Brain
- You invoke with `/ai-employee.check`
- Reads vault files
- Applies Company Handbook rules
- Makes decisions
- Writes results back to vault

### 4. You = Final Authority
- High-risk actions need YOUR approval
- You move files in Obsidian to approve/reject
- You can override any decision
- You're always in control

---

## What Makes Bronze Tier Special

### Human-in-the-Loop Safety
- Payments > $500 → Need approval
- New contacts → Need approval
- Sensitive actions → Need approval
- Everything else → Can auto-execute

### Complete Transparency
- Every decision logged
- Every action recorded
- Dashboard shows real-time status
- Audit trail in Logs/

### Manual Execution (Bronze Tier)
- Agent provides instructions
- You execute manually
- Safe for testing
- No risk of accidental actions

**Silver Tier** will add:
- Automatic email sending (MCP server)
- Automatic social media posting
- Scheduled execution (cron)
- Multiple watchers (Gmail, WhatsApp)

**Gold Tier** will add:
- Automatic payments (bank integration)
- Accounting automation (Odoo)
- CEO briefing generation
- Full autonomous operation

---

## Troubleshooting

### "I don't see files in Needs_Action/"
- Check if FileSystemWatcher is running
- Drop a test file in bronze/dropzone/
- Wait 5 seconds
- Refresh Obsidian (Ctrl+R)

### "Agent Skill doesn't find files"
- Make sure you're in project root: `cd D:\AI-employee`
- Check vault path is correct
- Verify files exist: `ls vault/Needs_Action/`

### "I can't move files in Obsidian"
- Right-click the file
- Select "Move file to another folder"
- Choose destination folder
- Or drag-and-drop between folders

### "Agent Skill not working"
- Verify Claude Code is installed
- Check you're using correct command: `/ai-employee.check`
- Make sure skills are in .claude/commands/
- Try: `ls .claude/commands/ | grep ai-employee`

---

## Summary

**Bronze Tier Workflow:**
1. Drop file → Watcher detects → Creates in Needs_Action/
2. Run `/ai-employee.check` → Agent analyzes → Makes decision
3. If needs approval → Creates in Pending_Approval/ → You review
4. You approve → Move to Approved/ → Run `/ai-employee.check` again
5. Agent executes → Logs action → Moves to Done/ → Updates Dashboard

**You control everything through Obsidian!**

---

## Next Steps

1. **Test the workflow** with the steps above
2. **Try different amounts**:
   - $200 invoice (should auto-approve)
   - $750 invoice (should request approval)
3. **Customize rules** in Company_Handbook.md
4. **Review Dashboard** regularly
5. **Check Logs/** for audit trail

**Ready to test?** Start with Step 1 above!

---

**Files to Read:**
- `bronze/README.md` - Complete Bronze tier documentation
- `bronze/AGENT_SKILLS_GUIDE.md` - Detailed Agent Skills guide
- `bronze/OBSIDIAN_TESTING_GUIDE.md` - Full testing guide
- `vault/Company_Handbook.md` - Rules and thresholds
- `vault/Dashboard.md` - Current system status
