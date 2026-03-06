---
description: Execute approved actions and plans with audit logging
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Goal

Execute approved actions from /Approved folder or execute simple auto-approved actions. This is the "Action" phase of the Perception → Reasoning → Action architecture.

## Execution Steps

### 1. Load Context

Read the following files:
- `vault/Company_Handbook.md` - Execution rules and constraints
- `vault/Dashboard.md` - Current system state
- Action file from /Approved or plan from /Plans

### 2. Validate Execution Readiness

Check prerequisites:
- File is in /Approved (has human approval) OR is auto-approved per handbook
- All dependencies are met
- Required resources are available
- No conflicting actions in progress

If not ready, report blockers and exit.

### 3. Determine Action Type

Identify the action category:
- **Communication**: Email, WhatsApp, social media post
- **Financial**: Payment, invoice, accounting entry
- **Data**: File processing, logging, archiving
- **System**: Configuration, status update

### 4. Execute Action (Bronze Tier Scope)

**Bronze Tier Actions** (manual execution with logging):

**A. Communication Actions**
- Draft the message/email/post
- Display to user for manual sending
- Log the drafted content
- Mark as "executed (manual)"

**B. Financial Actions**
- Display payment details for manual processing
- Provide payment instructions
- Log the action request
- Mark as "executed (manual)"

**C. Data Actions**
- Process file (read, analyze, transform)
- Write results to appropriate vault folder
- Update Dashboard
- Mark as "executed (automated)"

**D. System Actions**
- Update Dashboard.md
- Move files between folders
- Create log entries
- Mark as "executed (automated)"

### 5. Dry-Run Mode

If DRY_RUN=true in environment:
- Simulate all actions
- Log what WOULD happen
- Do not make actual changes
- Report simulation results

### 6. Execution Logging

Log every action to `vault/Logs/<date>.json`:

```json
{
  "timestamp": "2026-03-06T10:45:00Z",
  "action_type": "execute_action",
  "action_id": "ACTION_20260306_104500",
  "source_file": "PLAN_20260306_103000_process-invoice.md",
  "action_category": "financial",
  "action_description": "Process payment of $750 to Client A",
  "execution_mode": "manual",
  "dry_run": false,
  "status": "completed",
  "result": "Payment instructions provided to user",
  "duration_seconds": 15
}
```

### 7. Update Status

After execution:
- Move source file from /Approved to /Done
- Update plan status to "completed" (if from plan)
- Update Dashboard with execution results
- Record metrics (if applicable)

### 8. Post-Execution Validation

Verify execution success:
- Check expected outcomes
- Validate state changes
- Confirm no errors occurred
- Update success metrics

### 9. Error Handling

If execution fails:
- Log error details to vault/Logs/errors.json
- Move file to /Needs_Action/errors/
- Create incident report
- Notify user of failure
- Suggest remediation steps

## Output Format

```
[BRONZE TIER] Action Execution Report
======================================
Action ID: ACTION_20260306_104500
Type: Financial (Payment)
Mode: Manual (Bronze tier)

Execution Summary:
✓ Validated approval
✓ Checked prerequisites
✓ Generated payment instructions
✓ Logged action
✓ Updated Dashboard

Manual Steps Required:
1. Log into bank account
2. Process payment: $750 to Client A
3. Reference: INV-2026-001
4. Mark as complete in Dashboard

Status: Awaiting Manual Completion
Next: Update Dashboard when payment confirmed
```

## Bronze Tier Limitations

In Bronze tier, most actions are **logged but executed manually**:
- ❌ No email sending (requires Silver tier MCP server)
- ❌ No payment automation (requires Gold tier bank integration)
- ❌ No social media posting (requires Silver tier integration)
- ✅ File processing (automated)
- ✅ Logging and auditing (automated)
- ✅ Dashboard updates (automated)

## Silver Tier Preview

In Silver tier, this skill will integrate with MCP servers:
- Email MCP: Send emails automatically
- Calendar MCP: Schedule events
- Browser MCP: Interact with web services

## Gold Tier Preview

In Gold tier, this skill will integrate with:
- Odoo MCP: Accounting automation
- Bank API: Payment automation
- Social media APIs: Auto-posting

## Operating Principles

### Safety First
- Validate approval before execution
- Respect dry-run mode
- Log everything
- Fail safely (no partial executions)

### Transparency
- Clear execution logs
- Status updates in Dashboard
- Audit trail for compliance

### Human-in-the-Loop
- Manual execution for high-risk actions (Bronze tier)
- Clear instructions for manual steps
- Confirmation checkpoints

## Integration Points

This skill integrates with:
- `/ai-employee.process-file` (for simple auto-approved actions)
- `/ai-employee.create-plan` (executes approved plans)
- Human approval workflow (reads from /Approved)
- MCP servers (Silver tier and above)

---

**Bronze Tier Requirement**: This skill fulfills the "All AI functionality as Agent Skills" requirement by implementing the action execution phase with proper logging and human-in-the-loop safety.
