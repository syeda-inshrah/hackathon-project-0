---
description: Create execution plans for multi-step tasks and complex actions
---

## User Input

```text
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Goal

Create detailed execution plans for complex, multi-step tasks. Plans are stored in vault/Plans/ and serve as blueprints for task execution. This implements the Perception → Reasoning → Action architecture.

## Execution Steps

### 1. Load Context

Read the following files:
- `vault/Company_Handbook.md` - Rules and constraints
- `vault/Business_Goals.md` - Objectives and priorities
- Source file from /Needs_Action or /Pending_Approval

### 2. Analyze Task Complexity

Determine if the task requires a plan:
- Multiple steps (>2 actions)
- Cross-domain integration (email + payment + social)
- Dependencies between actions
- Risk assessment needed
- Resource allocation required

If task is simple (1-2 steps), suggest using `/ai-employee.process-file` instead.

### 3. Create Plan Structure

Generate a plan file in `vault/Plans/PLAN_<timestamp>_<task-name>.md`:

```markdown
---
type: execution_plan
created: 2026-03-06T10:30:00Z
status: draft
source_file: FILE_20260306_103000_invoice.md
priority: P2
estimated_duration: 30 minutes
risk_level: medium
requires_approval: true
---

# Execution Plan: Process Invoice and Send Payment

## Objective
Process invoice from Client A for $750, verify against contract, execute payment, and send confirmation email.

## Context
- Invoice received: 2026-03-06
- Amount: $750 USD
- Client: Client A
- Contract: Active (signed 2025-12-01)
- Payment threshold: $500 (requires approval)

## Steps

### Step 1: Verify Invoice
- [ ] Check invoice details against contract
- [ ] Verify amount matches agreed rate
- [ ] Confirm payment terms (Net 30)
- **Risk**: Low
- **Approval**: Not required

### Step 2: Request Payment Approval
- [ ] Create approval request in /Pending_Approval
- [ ] Include invoice details and verification results
- [ ] Wait for human approval
- **Risk**: None (human decision)
- **Approval**: Required (amount > $500)

### Step 3: Execute Payment (After Approval)
- [ ] Process payment via bank API (Gold tier) or manual
- [ ] Log transaction to vault/Accounting
- [ ] Update Dashboard with payment status
- **Risk**: High (financial transaction)
- **Approval**: Already obtained in Step 2

### Step 4: Send Confirmation
- [ ] Draft confirmation email to client
- [ ] Include payment reference number
- [ ] Send via email MCP server (Silver tier) or manual
- **Risk**: Low
- **Approval**: Not required (routine communication)

### Step 5: Archive and Log
- [ ] Move invoice to /Done
- [ ] Log complete workflow to vault/Logs
- [ ] Update Business_Goals metrics
- **Risk**: None
- **Approval**: Not required

## Dependencies
- Step 2 must complete before Step 3
- Step 3 must complete before Step 4
- All steps sequential (no parallelization)

## Success Criteria
- Invoice verified and matches contract
- Payment approved by human
- Payment executed successfully
- Client notified with confirmation
- All actions logged

## Rollback Plan
If any step fails:
- Step 1 failure: Flag for manual review
- Step 2 failure: Cannot proceed (human decision required)
- Step 3 failure: Retry once, then escalate to human
- Step 4 failure: Log error, manual follow-up needed

## Estimated Timeline
- Step 1: 5 minutes (automated)
- Step 2: Variable (human approval time)
- Step 3: 10 minutes (automated)
- Step 4: 5 minutes (automated)
- Step 5: 2 minutes (automated)

## Notes
- Bronze tier: Steps 3 and 4 are manual (no MCP servers yet)
- Silver tier: Step 4 can be automated with email MCP
- Gold tier: Step 3 can be automated with bank/Odoo integration

---
*Created by ai-employee.create-plan skill*
```

### 4. Risk Assessment

Evaluate each step for:
- **Financial risk**: Monetary transactions, payments
- **Reputational risk**: Public communications, social media
- **Operational risk**: System changes, data modifications
- **Compliance risk**: Legal, regulatory requirements

Assign risk levels: Low, Medium, High, Critical

### 5. Approval Requirements

Determine which steps need human approval:
- Check Company Handbook thresholds
- Flag high-risk steps
- Identify irreversible actions
- Mark approval checkpoints in plan

### 6. Save Plan

Write the plan to `vault/Plans/PLAN_<timestamp>_<task-name>.md`

### 7. Create Execution Trigger

If plan is ready for execution:
- Move source file from /Needs_Action to /Plans (link in plan)
- If requires approval: Create approval request in /Pending_Approval
- If no approval needed: Mark plan as ready for execution

### 8. Update Dashboard

Update `vault/Dashboard.md`:
- Add plan to "Active Plans" section
- Update plan count
- Set status to "Awaiting Approval" or "Ready to Execute"

## Output Format

```
[BRONZE TIER] Plan Created
===========================
Plan ID: PLAN_20260306_103000_process-invoice
Source: FILE_20260306_103000_invoice.md
Priority: P2
Risk Level: Medium
Requires Approval: Yes

Steps: 5
- Automated: 4
- Manual: 1 (approval)

Next Action:
→ Approval request created in /Pending_Approval
→ Review and approve to proceed with execution

Plan Location: vault/Plans/PLAN_20260306_103000_process-invoice.md
```

## Integration Points

This skill integrates with:
- `/ai-employee.process-file` (calls this skill for complex tasks)
- `/ai-employee.execute-action` (executes approved plans)
- Human approval workflow (Bronze tier: manual review)

## Operating Principles

### Clarity
- Plans must be human-readable
- Each step clearly defined
- Dependencies explicitly stated

### Safety
- Risk assessment for every step
- Approval gates for high-risk actions
- Rollback plans for failures

### Traceability
- Link to source file
- Timestamp all actions
- Audit trail in logs

---

**Bronze Tier Requirement**: This skill fulfills the "Claude reasoning loop that creates Plan.md files" requirement (Silver tier preview) and demonstrates the architecture for Bronze tier.
