# Personal AI Employee Constitution

## Core Principles

### I. Local-First Architecture (NON-NEGOTIABLE)
**Privacy and data sovereignty are paramount.**
- All sensitive data (credentials, personal communications, financial records) MUST remain on local machine
- Obsidian vault is the single source of truth for state and memory
- Cloud components (if any) operate in draft-only mode; final actions execute locally
- No secrets, tokens, or session data may sync to cloud storage
- Vault structure: `/Needs_Action`, `/Plans`, `/Done`, `/Logs`, `/Pending_Approval`, `/Approved`, `/Rejected`

### II. Human-in-the-Loop (HITL) Safety
**AI proposes, human approves for sensitive actions.**

**Auto-Approve Thresholds:**
- Email replies to known contacts (in address book)
- Recurring payments < $50 to existing payees
- Scheduled social media posts (pre-approved content)
- File operations within vault (create, read, update)

**Always Require Approval:**
- Emails to new contacts or bulk sends
- Any payment to new payee or > $100
- Social media replies or direct messages
- File deletions or moves outside vault
- Any destructive git operations (force push, reset --hard)

**Approval Mechanism:**
- AI writes approval request to `/Pending_Approval/<ACTION>_<ID>.md`
- Human moves file to `/Approved` or `/Rejected`
- Orchestrator watches `/Approved` and triggers MCP action
- All approvals logged with timestamp and outcome

### III. Agent Skills First
**All AI functionality MUST be implemented as Agent Skills.**
- Every autonomous capability (email triage, invoice generation, social posting) is a discrete skill
- Skills are versioned, documented, and independently testable
- Skills declare their required MCP servers and approval thresholds
- Skills follow naming convention: `<domain>-<action>` (e.g., `email-triage`, `invoice-generate`)
- Reference: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview

### IV. Security & Credential Management
**Never store credentials in plain text or in vault.**

**Required Practices:**
- Use environment variables for API keys (`.env` file, added to `.gitignore`)
- Use OS-native secrets managers (macOS Keychain, Windows Credential Manager, 1Password CLI)
- Rotate credentials monthly and after any suspected breach
- Implement rate limiting (max 10 emails/hour, max 3 payments/hour)
- Support `DRY_RUN=true` mode for all action scripts (logs intent without executing)

**Forbidden:**
- Committing `.env`, `credentials.json`, or any secrets to git
- Storing banking credentials in Obsidian vault
- Skipping git hooks (`--no-verify`) unless explicitly requested
- Auto-approving payments to new recipients

### V. Modular Architecture (Perception → Reasoning → Action)
**Clear separation of concerns across three layers.**

**Perception Layer (Watchers):**
- Lightweight Python scripts monitoring external sources (Gmail, WhatsApp, file system, bank APIs)
- Write new items as `.md` files to `/Needs_Action` with structured frontmatter
- Run as daemon processes via PM2 or supervisord
- Implement exponential backoff retry for transient errors

**Reasoning Layer (Claude Code):**
- Reads `/Needs_Action`, `/Company_Handbook.md`, `/Business_Goals.md`
- Creates `/Plans/<PLAN_ID>.md` with checkboxes for multi-step tasks
- Uses Ralph Wiggum loop (Stop hook) for autonomous task completion
- Writes approval requests for sensitive actions

**Action Layer (MCP Servers):**
- Node.js/Python servers exposing capabilities (email, browser, calendar, Odoo)
- Configured in `~/.config/claude-code/mcp.json`
- Execute only after approval (for sensitive actions) or directly (for safe actions)
- Log all actions to `/Logs/YYYY-MM-DD.json`

### VI. Observability & Audit Logging (NON-NEGOTIABLE)
**Every action must be logged for review and debugging.**

**Required Log Format:**
```json
{
  "timestamp": "2026-03-01T10:30:00Z",
  "action_type": "email_send | payment | social_post | file_operation",
  "actor": "claude_code | watcher | mcp_server",
  "target": "recipient@example.com | payee_name | file_path",
  "parameters": {"subject": "...", "amount": 100},
  "approval_status": "approved | auto_approved | rejected",
  "approved_by": "human | auto",
  "result": "success | failure | timeout",
  "error": "error message if failed"
}
```

**Log Retention:**
- Store in `/Logs/YYYY-MM-DD.json`
- Retain minimum 90 days
- Weekly review required (15 minutes)
- Monthly comprehensive audit (1 hour)

**Monitoring:**
- Watchdog process monitors Orchestrator, Watchers, MCP servers
- Auto-restart on crash with notification
- Health checks every 60 seconds

### VII. Error Recovery & Graceful Degradation
**System must degrade gracefully when components fail.**

**Error Categories & Recovery:**
- **Transient** (network timeout, rate limit): Exponential backoff retry (max 3 attempts)
- **Authentication** (expired token): Alert human, pause operations, do NOT retry
- **Logic** (Claude misinterprets): Queue for human review
- **Data** (corrupted file): Quarantine + alert
- **System** (orchestrator crash): Watchdog auto-restart + notify

**Graceful Degradation:**
- Gmail API down → Queue outgoing emails locally, process when restored
- Banking API timeout → NEVER retry payments automatically, require fresh approval
- Claude Code unavailable → Watchers continue collecting, queue grows
- Obsidian vault locked → Write to temp folder, sync when available

**Forbidden:**
- Retrying payments automatically after failure
- Skipping approval steps due to errors
- Silently dropping tasks without logging

## Security Requirements

### Credential Management
- `.env` file for local development (MUST be in `.gitignore`)
- OS-native secrets manager for production credentials
- No credentials in Obsidian vault or git repository
- Monthly credential rotation schedule

### Sandboxing & Isolation
- `DEV_MODE` flag prevents real external actions during development
- `--dry-run` flag for all action scripts (logs without executing)
- Separate test/sandbox accounts for Gmail, banking during development
- Rate limiting on all external actions

### Permission Boundaries
See Principle II (HITL Safety) for auto-approve vs. always-approve thresholds.

## Operational Requirements

### Watcher Scripts
- Inherit from `BaseWatcher` class with standard interface
- Implement `check_for_updates()` and `create_action_file(item)`
- Run as daemon processes (PM2 recommended)
- Log to dedicated files: `/Logs/watchers/<watcher_name>.log`
- Check intervals: Gmail (120s), WhatsApp (30s), File System (real-time via watchdog)

### MCP Servers
- Configured in `~/.config/claude-code/mcp.json`
- Each server declares capabilities and required environment variables
- Support both headless and interactive modes (for browser MCP)
- Implement timeout handling (default 30s, configurable)

### Orchestrator
- Master Python process coordinating Watchers, Claude Code, MCP servers
- Watches `/Needs_Action` and `/Approved` folders
- Triggers Claude Code with Ralph Wiggum loop for task completion
- Implements scheduling for periodic tasks (daily briefing, weekly audit)
- Runs as daemon via PM2 or systemd

### Ralph Wiggum Loop
- Stop hook pattern for autonomous multi-step task completion
- Re-injects prompt until task file moves to `/Done` or max iterations reached
- Max iterations: 10 (configurable)
- Completion strategies: promise-based (`<promise>TASK_COMPLETE</promise>`) or file-movement
- Reference: https://github.com/anthropics/claude-code/tree/main/.claude/plugins/ralph-wiggum

## Code Quality Standards

### Python Code
- Python 3.13+ required
- Type hints mandatory for all function signatures
- Use `uv` for dependency management
- Follow PEP 8 style guide
- Docstrings for all classes and public methods
- Error handling: specific exceptions, no bare `except:`

### Node.js Code (MCP Servers)
- Node.js v24+ LTS required
- TypeScript preferred for type safety
- ESM modules (not CommonJS)
- Async/await (no callbacks)
- Proper error propagation to Claude Code

### Testing Requirements
- Unit tests for all Watcher classes
- Integration tests for MCP servers
- End-to-end test for complete flow (trigger → reasoning → approval → action)
- Dry-run mode tests (verify no external actions in test mode)
- Test coverage minimum: 70% for core logic

### Documentation
- README.md with setup instructions and architecture diagram
- Each Watcher/MCP server has dedicated README
- Security disclosure document (how credentials are handled)
- Demo video (5-10 minutes) showing key features

## Technology Stack

### Required Components
- **Claude Code**: Primary reasoning engine (Sonnet 4.6 or via Claude Code Router)
- **Obsidian**: Knowledge base and dashboard (v1.10.6+)
- **Python**: 3.13+ for Watchers and Orchestrator
- **Node.js**: v24+ LTS for MCP servers
- **Git**: Version control for vault (GitHub Desktop recommended)

### Optional Components (Gold/Platinum Tier)
- **Odoo Community**: Self-hosted accounting system (v19+)
- **PM2**: Process manager for daemon scripts
- **Playwright**: Browser automation for WhatsApp, payment portals
- **Cloud VM**: Oracle Cloud Free Tier for 24/7 operation (Platinum)

## Development Workflow

### Feature Development
1. Create feature spec in `/specs/<feature>/spec.md`
2. Generate plan in `/specs/<feature>/plan.md`
3. Break down into tasks in `/specs/<feature>/tasks.md`
4. Implement as Agent Skill with tests
5. Test in dry-run mode first
6. Deploy to production with monitoring

### Git Workflow
- Never force push to main/master
- Never skip hooks (`--no-verify`) unless explicitly requested
- Create new commits (not amend) unless explicitly requested
- Commit message format: `<type>: <description>\n\nCo-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>`
- Types: feat, fix, docs, refactor, test, chore

### Code Review
- All changes require self-review against constitution
- Security checklist: credentials, approval thresholds, logging
- Test coverage verified
- Documentation updated

## Governance

### Constitution Authority
- This constitution supersedes all other practices and guidelines
- All development decisions must align with core principles
- Violations require explicit justification and documentation

### Amendment Process
1. Propose amendment with rationale
2. Document impact on existing code
3. Create migration plan if needed
4. Update version number and last amended date
5. Notify all team members

### Compliance
- All PRs must verify compliance with constitution
- Weekly constitution review during team meetings
- Quarterly comprehensive audit of codebase against principles

### Oversight Schedule
- **Daily**: 2-minute dashboard check
- **Weekly**: 15-minute action log review
- **Monthly**: 1-hour comprehensive audit
- **Quarterly**: Full security and access review

**Version**: 1.0.0 | **Ratified**: 2026-03-01 | **Last Amended**: 2026-03-01
