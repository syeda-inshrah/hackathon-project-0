---
description: Main entry point for Personal AI Employee - checks vault and processes pending tasks
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Goal

This is the main orchestration skill for the Personal AI Employee. It checks the vault for pending work, processes files, and coordinates the Perception → Reasoning → Action workflow.

## Execution Steps

### 1. System Status Check

Check the current state of the AI Employee:
- Read `vault/Dashboard.md` for current status
- Check if FileSystemWatcher is running (Bronze tier)
- Verify vault structure is intact

### 2. Scan for Pending Work

Check all input folders for work items:

**Priority 1: Approved Actions**
- Scan `vault/Approved/` for approved items ready to execute
- If found, call `/ai-employee.execute-action` for each

**Priority 2: Pending Approvals**
- Scan `vault/Pending_Approval/` for items awaiting human decision
- Report count and list items needing attention
- Do NOT auto-process (requires human approval)

**Priority 3: New Files**
- Scan `vault/Needs_Action/` for new files with status: pending
- If found, call `/ai-employee.process-file` for each

**Priority 4: Active Plans**
- Scan `vault/Plans/` for plans with status: ready
- Check if prerequisites are met
- If ready and approved, call `/ai-employee.execute-action`

### 3. Process Work Items

For each work item found (in priority order):
- Log the processing start
- Call the appropriate skill:
  - `/ai-employee.process-file` for new files
  - `/ai-employee.create-plan` for complex tasks (called by process-file)
  - `/ai-employee.execute-action` for approved actions
- Handle errors gracefully
- Continue with next item even if one fails

### 4. Update Dashboard

After processing all items, update `vault/Dashboard.md`:
- Current timestamp
- Files processed count
- Actions executed count
- Items pending approval count
- System status

### 5. Generate Summary Report

Provide a comprehensive status report:

```
[BRONZE TIER] Personal AI Employee Status
==========================================
Last Check: 2026-03-06 10:45:00

Vault Status:
✓ FileSystemWatcher: Running
✓ Vault Structure: OK
✓ Dashboard: Updated

Work Processed:
- Needs_Action: 2 files processed
- Approved: 1 action executed
- Plans: 0 active plans

Pending Your Attention:
⚠ Pending_Approval: 1 item needs review
  → APPROVAL_20260306_103000_payment.md ($750 payment)

Recent Activity:
- 10:30 - Processed invoice from Client A
- 10:35 - Created payment approval request
- 10:45 - System check completed

Next Steps:
1. Review items in /Pending_Approval
2. FileSystemWatcher continues monitoring dropzone
3. Run /ai-employee.check again to process new items
```

## Operating Modes

### Interactive Mode (Default)
- Process all pending items
- Report results
- Wait for next invocation

### Watch Mode (Future: Silver Tier)
- Continuous monitoring
- Auto-process on new files
- Scheduled checks (cron/Task Scheduler)

### Dry-Run Mode
- Simulate all actions
- No actual changes
- Report what would happen

## User Arguments

The skill accepts optional arguments:

- `check` or empty: Run full system check and process pending work
- `status`: Show status only, don't process
- `process <file>`: Process specific file only
- `approve <id>`: Approve specific item and execute
- `reject <id>`: Reject specific item and move to /Rejected

Examples:
```
/ai-employee.check
/ai-employee.check status
/ai-employee.check process FILE_20260306_103000_invoice.md
/ai-employee.check approve APPROVAL_20260306_103000_payment
```

## Integration with FileSystemWatcher

The FileSystemWatcher (Bronze tier) runs continuously in the background:
- Monitors `bronze/dropzone/` for new files
- Creates action files in `vault/Needs_Action/`
- This skill processes those action files

Workflow:
1. User drops file in `bronze/dropzone/`
2. FileSystemWatcher detects it (< 5 seconds)
3. FileSystemWatcher creates `FILE_*.md` in `vault/Needs_Action/`
4. User runs `/ai-employee.check`
5. This skill calls `/ai-employee.process-file`
6. File is processed according to Company Handbook rules

## Error Handling

If errors occur:
- Log to `vault/Logs/errors.json`
- Continue processing other items
- Report errors in summary
- Suggest remediation steps

## Bronze Tier Scope

This skill coordinates Bronze tier functionality:
- ✅ File system monitoring (via FileSystemWatcher)
- ✅ File processing with Company Handbook rules
- ✅ Plan creation for complex tasks
- ✅ Action execution with logging
- ✅ Human-in-the-loop approval workflow
- ✅ Dashboard updates
- ✅ Audit logging

## Silver Tier Preview

In Silver tier, this skill will add:
- Scheduled execution (cron/Task Scheduler)
- Multiple watchers (Gmail, WhatsApp, LinkedIn)
- MCP server integration for actions
- Automatic processing without manual invocation

## Operating Principles

### Proactive
- Check all folders for pending work
- Process items in priority order
- Report status clearly

### Safe
- Respect approval workflows
- Log all actions
- Fail gracefully

### Transparent
- Clear status reports
- Audit trail
- Dashboard updates

## Quick Start

To use the Personal AI Employee:

1. **Start the watcher** (in separate terminal):
   ```bash
   cd bronze
   python src/orchestrator.py
   ```

2. **Drop a file** in `bronze/dropzone/`

3. **Run this skill**:
   ```
   /ai-employee.check
   ```

4. **Review approvals** if needed:
   - Check `vault/Pending_Approval/`
   - Move approved items to `vault/Approved/`
   - Run `/ai-employee.check` again

5. **Check results**:
   - View `vault/Dashboard.md` for status
   - Check `vault/Done/` for completed items
   - Review `vault/Logs/` for audit trail

---

**Bronze Tier Requirement**: This skill fulfills the "All AI functionality as Agent Skills" requirement by providing the main orchestration layer that coordinates all other skills and implements the complete Bronze tier workflow.
