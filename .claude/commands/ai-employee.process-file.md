---
description: Process files from /Needs_Action and determine appropriate actions based on Company Handbook rules
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Goal

Process incoming files from the vault's /Needs_Action folder, analyze their content, and determine the appropriate action based on Company Handbook rules. This is the core reasoning skill for the Personal AI Employee Bronze tier.

## Execution Steps

### 1. Load Context

Read the following files from the vault to understand the rules and current state:
- `vault/Company_Handbook.md` - Rules of engagement, approval thresholds, policies
- `vault/Business_Goals.md` - Business objectives, metrics, audit rules
- `vault/Dashboard.md` - Current system status

### 2. Identify Files to Process

Scan `vault/Needs_Action/` for files with status: pending
- Look for files matching pattern: `FILE_*.md` or `EMAIL_*.md` or `WHATSAPP_*.md`
- Read the metadata from the frontmatter (YAML)
- If user provided specific file name in $ARGUMENTS, process only that file

### 3. Analyze File Content

For each file to process:
- Read the actual file content (not just the metadata)
- Determine file type (invoice, contract, email, message, document, etc.)
- Extract key information:
  - Sender/source
  - Subject/topic
  - Amount (if financial)
  - Urgency/priority
  - Required action

### 4. Apply Company Handbook Rules

Based on the file analysis, determine the appropriate action:
- **Email responses**: Check if auto-response is allowed or needs approval
- **Payments**: Check approval threshold (e.g., >$500 needs approval)
- **Social media**: Check posting guidelines
- **Tasks**: Determine if it can be auto-executed or needs planning

### 5. Determine Action Path

Choose one of the following paths:

**Path A: Auto-Execute (Low Risk)**
- Simple acknowledgment emails
- Routine tasks under approval threshold
- Information logging only
- Move to /Done with execution log

**Path B: Create Plan (Multi-Step)**
- Complex tasks requiring multiple steps
- Cross-domain actions (e.g., invoice + payment + email)
- Call `/ai-employee.create-plan` skill with the file details

**Path C: Request Approval (High Risk/Value)**
- Payments above threshold
- Sensitive communications
- Business-critical decisions
- Move to /Pending_Approval with approval request

### 6. Execute or Delegate

Based on the chosen path:
- **Auto-Execute**: Perform the action, log to vault/Logs/, move file to /Done
- **Create Plan**: Invoke the create-plan skill
- **Request Approval**: Create approval request file in /Pending_Approval

### 7. Update Dashboard

Update `vault/Dashboard.md` with:
- Processed file count
- Actions taken
- Items pending approval
- Current timestamp

### 8. Audit Logging

Log all actions to `vault/Logs/<date>.json`:
```json
{
  "timestamp": "2026-03-06T10:30:00Z",
  "action": "process_file",
  "file": "FILE_20260306_103000_invoice.md",
  "decision": "request_approval",
  "reason": "Amount $750 exceeds $500 threshold",
  "dry_run": false
}
```

## Operating Principles

### Safety First
- Always check approval thresholds before executing
- Default to requesting approval when uncertain
- Never execute destructive actions without explicit approval
- Respect dry-run mode from environment

### Transparency
- Log every decision with clear reasoning
- Update Dashboard in real-time
- Provide audit trail for all actions

### Efficiency
- Process multiple files in batch when possible
- Avoid redundant reads of handbook/goals
- Cache rules during single execution

## Output Format

Provide a summary report:
```
[BRONZE TIER] File Processing Report
=====================================
Files Processed: 2
- FILE_20260306_103000_invoice.md → Pending Approval (Amount: $750)
- FILE_20260306_103100_email.md → Auto-Executed (Acknowledgment sent)

Actions Taken:
- Created approval request for invoice payment
- Sent auto-response email to client

Next Steps:
- Review /Pending_Approval for items needing your decision
- Check Dashboard for updated status
```

## Error Handling

If errors occur:
- Log error to vault/Logs/errors.json
- Move problematic file to vault/Needs_Action/errors/
- Continue processing remaining files
- Report errors in summary

## Integration Points

This skill integrates with:
- FileSystemWatcher (provides input files)
- `/ai-employee.create-plan` (for complex tasks)
- `/ai-employee.execute-action` (for approved actions)
- MCP servers (Silver tier and above)

---

**Bronze Tier Requirement**: This skill fulfills the "All AI functionality as Agent Skills" requirement by implementing the core reasoning loop for file processing.
