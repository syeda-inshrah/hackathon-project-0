# Personal AI Employee

**Version**: 0.1.0 | **Status**: In Development

A local-first, autonomous AI agent that manages personal and business affairs 24/7 using Claude Code and Obsidian.

## Project Overview

This project implements a "Digital FTE" (Full-Time Equivalent) - an AI employee that:
- Monitors Gmail, WhatsApp, and file system for incoming tasks
- Reasons about actions using Claude Code
- Executes approved actions via MCP servers
- Maintains audit logs and generates weekly CEO briefings

**Architecture**: Perception (Watchers) → Reasoning (Claude Code) → Action (MCP Servers)

## Prerequisites

### Required Software
- [Claude Code](https://claude.com/product/claude-code) - Active subscription or free Gemini API
- [Obsidian](https://obsidian.md/download) - v1.10.6+
- [Python](https://www.python.org/downloads/) - 3.13+
- [Node.js](https://nodejs.org/) - v24+ LTS
- [Git](https://git-scm.com/) - Latest stable

### Hardware Requirements
- Minimum: 8GB RAM, 4-core CPU, 20GB free disk
- Recommended: 16GB RAM, 8-core CPU, SSD storage

## Quick Start

### 1. Clone and Setup

```bash
# Clone repository
git clone <your-repo-url>
cd AI-employee

# Install Python dependencies
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -r requirements.txt

# Install Node.js dependencies (for MCP servers)
npm install
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials
# NEVER commit .env to git!
```

### 3. Open Obsidian Vault

1. Open Obsidian
2. Click "Open folder as vault"
3. Select `D:\AI-employee\vault`
4. Review Dashboard.md, Company_Handbook.md, Business_Goals.md

### 4. Start Watchers

```bash
# Start orchestrator (manages all watchers)
python src/orchestrator.py

# Or start individual watchers
python src/watchers/gmail_watcher.py
python src/watchers/filesystem_watcher.py
```

### 5. Run Claude Code

```bash
# Point Claude Code at the vault
cd vault
claude

# Or use with specific prompt
claude "Check /Needs_Action and process pending tasks"
```

## Project Structure

```
AI-employee/
├── vault/                          # Obsidian vault (knowledge base)
│   ├── Dashboard.md               # Real-time status dashboard
│   ├── Company_Handbook.md        # Rules and policies
│   ├── Business_Goals.md          # Objectives and metrics
│   ├── Needs_Action/              # Incoming tasks from watchers
│   ├── Plans/                     # Claude's execution plans
│   ├── Done/                      # Completed tasks
│   ├── Logs/                      # Audit logs
│   ├── Pending_Approval/          # Actions awaiting approval
│   ├── Approved/                  # Approved actions
│   └── Rejected/                  # Rejected actions
├── src/
│   ├── watchers/                  # Perception layer
│   │   ├── base_watcher.py       # Abstract base class
│   │   ├── gmail_watcher.py      # Gmail monitoring
│   │   ├── whatsapp_watcher.py   # WhatsApp monitoring
│   │   └── filesystem_watcher.py # File drop monitoring
│   ├── mcp_servers/               # Action layer
│   │   ├── email_mcp/            # Email sending
│   │   └── browser_mcp/          # Browser automation
│   ├── orchestrator.py            # Master coordinator
│   └── utils/                     # Shared utilities
├── .specify/                      # Spec-Driven Development artifacts
│   └── memory/
│       └── constitution.md        # Project principles
├── history/
│   ├── prompts/                   # Prompt History Records
│   └── adr/                       # Architecture Decision Records
├── .env.example                   # Environment template
├── .gitignore                     # Git ignore rules
├── requirements.txt               # Python dependencies
├── package.json                   # Node.js dependencies
└── README.md                      # This file
```

## Hackathon Tier: Bronze (Minimum Viable)

**Current Status**: 🟡 In Progress

- [x] Obsidian vault with Dashboard.md and Company_Handbook.md
- [x] Basic folder structure: /Needs_Action, /Plans, /Done
- [ ] One working Watcher script (Gmail OR file system)
- [ ] Claude Code reading from and writing to vault
- [ ] All AI functionality as Agent Skills

## Security & Privacy

### Credential Management
- All credentials stored in `.env` (never committed to git)
- Use OS-native secrets manager for production
- Monthly credential rotation recommended

### Human-in-the-Loop (HITL)
- Sensitive actions require approval (payments, new contacts, bulk emails)
- Approval workflow: AI writes to `/Pending_Approval` → Human moves to `/Approved`
- All actions logged to `/Logs` with timestamp and outcome

### Data Privacy
- **Local-First**: All sensitive data stays on your machine
- **No Cloud Sync**: Credentials and personal data never sync to cloud
- **Audit Logs**: 90-day retention, review weekly

## Configuration

### Watcher Settings

Edit `src/watchers/config.py`:

```python
GMAIL_CHECK_INTERVAL = 120  # seconds
WHATSAPP_CHECK_INTERVAL = 30  # seconds
FILESYSTEM_WATCH_PATH = "D:/AI-employee/dropzone"
```

### Approval Thresholds

Edit `vault/Company_Handbook.md` to customize:
- Email auto-approve rules
- Payment limits
- Social media posting rules

### MCP Servers

Configure in `~/.config/claude-code/mcp.json`:

```json
{
  "servers": [
    {
      "name": "email",
      "command": "node",
      "args": ["D:/AI-employee/src/mcp_servers/email_mcp/index.js"],
      "env": {
        "GMAIL_CREDENTIALS": "D:/AI-employee/.credentials/gmail.json"
      }
    }
  ]
}
```

## Usage Examples

### Example 1: Email Triage
1. Gmail Watcher detects important email
2. Creates `EMAIL_<id>.md` in `/Needs_Action`
3. Claude Code reads email, creates plan
4. Drafts reply, writes to `/Pending_Approval`
5. You review and move to `/Approved`
6. Email MCP sends reply
7. Task moved to `/Done`, logged

### Example 2: Invoice Generation
1. WhatsApp message: "Can you send me the invoice?"
2. WhatsApp Watcher creates `WHATSAPP_<id>.md`
3. Claude Code identifies client, calculates amount
4. Generates invoice PDF, drafts email
5. Writes approval request to `/Pending_Approval`
6. You approve
7. Email sent, transaction logged

## Troubleshooting

### Watchers Not Running
```bash
# Check if processes are running
ps aux | grep watcher

# Restart orchestrator
python src/orchestrator.py
```

### Claude Code Can't Read Vault
```bash
# Ensure you're in the vault directory
cd vault

# Or use --cwd flag
claude --cwd D:/AI-employee/vault
```

### Gmail API 403 Forbidden
- Enable Gmail API in Google Cloud Console
- Verify OAuth consent screen
- Check credentials.json path

## Development Roadmap

### Phase 1: Bronze Tier (Current)
- [ ] Base watcher implementation
- [ ] File system watcher
- [ ] Claude Code integration
- [ ] Basic logging

### Phase 2: Silver Tier
- [ ] Gmail watcher
- [ ] WhatsApp watcher
- [ ] Email MCP server
- [ ] HITL approval workflow
- [ ] Scheduling (cron/Task Scheduler)

### Phase 3: Gold Tier
- [ ] Odoo accounting integration
- [ ] Social media integrations (LinkedIn, Facebook, Instagram, Twitter)
- [ ] Weekly CEO briefing
- [ ] Ralph Wiggum loop
- [ ] Error recovery

### Phase 4: Platinum Tier
- [ ] Cloud deployment (24/7)
- [ ] Cloud/Local work-zone specialization
- [ ] Vault sync (Git/Syncthing)
- [ ] Production monitoring

## Contributing

This is a hackathon project. Contributions welcome after initial submission.

## License

MIT License - See LICENSE file for details

## Resources

- [Hackathon Document](./Personal%20AI%20Employee%20Hackathon%200_%20Building%20Autonomous%20FTEs%20in%202026.md)
- [Constitution](./.specify/memory/constitution.md)
- [Claude Code Docs](https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows)
- [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [MCP Introduction](https://modelcontextprotocol.io/introduction)

## Support

- Weekly Research Meetings: Wednesdays 10:00 PM (Zoom)
- Meeting ID: 871 8870 7642 | Passcode: 744832
- YouTube: https://www.youtube.com/@panaversity

---

**Built with**: Claude Code, Obsidian, Python, Node.js
**Hackathon**: Personal AI Employee Hackathon 0
**Version**: 0.1.0 | **Last Updated**: 2026-03-01
