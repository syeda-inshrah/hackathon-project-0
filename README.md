# Personal AI Employee - Hackathon Project

**Hackathon**: Personal AI Employee Hackathon 0: Building Autonomous FTEs in 2026
**Status**: Bronze Tier Complete ✅ | Silver Tier Ready
**Repository**: Multi-tier implementation structure

## Project Overview

This repository contains a complete implementation of the Personal AI Employee hackathon project, organized by tier for progressive development and testing.

## Repository Structure

```
AI-employee/
├── bronze/                          # Bronze Tier (COMPLETE ✅)
│   ├── vault/                      # Obsidian knowledge base
│   ├── src/                        # Python watchers & orchestrator
│   ├── dropzone/                   # File monitoring zone
│   └── README.md                   # Bronze tier documentation
├── silver/                          # Silver Tier (TODO)
│   └── (Gmail, WhatsApp, MCP servers)
├── gold/                            # Gold Tier (TODO)
│   └── (Odoo, social media, CEO briefing)
├── platinum/                        # Platinum Tier (TODO)
│   └── (Cloud deployment, 24/7 operation)
├── .specify/                        # Spec-Driven Development
│   └── memory/constitution.md      # Project principles
├── history/                         # Prompt History Records
└── README.md                        # This file
```

## Tier Status

### Bronze Tier ✅ COMPLETE
**Location**: `bronze/`
**Status**: Tested and verified (40/40 checks passed)
**Time**: 8-12 hours (completed)
**Completion Date**: 2026-03-06

**Deliverables**:
- ✅ Obsidian vault with Dashboard.md and Company_Handbook.md
- ✅ Complete folder structure: /Inbox, /Needs_Action, /Plans, /Done
- ✅ One working Watcher script (FileSystemWatcher)
- ✅ Claude Code integration with Agent Skills
- ✅ Four Agent Skills (check, process-file, create-plan, execute-action)
- ✅ Verification script (40 automated checks)
- ✅ End-to-end testing complete

**Test Results**:
```
File detection: < 5 seconds ✅
Action file creation: Success ✅
Metadata generation: Complete ✅
Audit logging: Working ✅
File archiving: Moved to _processed/ ✅
```

**Quick Start**:
```bash
cd bronze
pip install -r requirements.txt
python src/verify_setup.py
python src/orchestrator.py

# In another terminal, use Agent Skills
claude "/ai-employee.check"
```

See `bronze/README.md` and `bronze/AGENT_SKILLS_GUIDE.md` for detailed documentation.

### Silver Tier 🔄 READY TO START
**Location**: `silver/` (to be created)
**Estimated Time**: 20-30 hours
**Status**: Not started

**Planned Deliverables**:
- [ ] Gmail Watcher (OAuth2 + Gmail API)
- [ ] WhatsApp Watcher (Playwright automation)
- [ ] LinkedIn auto-posting integration
- [ ] Email MCP Server (Node.js)
- [ ] Human-in-the-loop approval workflow
- [ ] Claude reasoning loop (Plan.md generation)
- [ ] Scheduling (cron/Task Scheduler)
- [ ] Agent Skills implementation

### Gold Tier 📋 PLANNED
**Location**: `gold/` (to be created)
**Estimated Time**: 40+ hours
**Status**: Not started

**Planned Deliverables**:
- [ ] Odoo Community accounting integration
- [ ] Facebook, Instagram, Twitter integrations
- [ ] Weekly CEO briefing generation
- [ ] Ralph Wiggum loop (autonomous completion)
- [ ] Error recovery and graceful degradation
- [ ] Comprehensive audit logging
- [ ] Architecture documentation

### Platinum Tier 🚀 FUTURE
**Location**: `platinum/` (to be created)
**Estimated Time**: 60+ hours
**Status**: Not started

**Planned Deliverables**:
- [ ] 24/7 cloud deployment (Oracle Cloud Free Tier)
- [ ] Cloud/Local work-zone specialization
- [ ] Vault sync (Git/Syncthing)
- [ ] Production monitoring and health checks
- [ ] Odoo on cloud VM with HTTPS

## Architecture

### Core Principles (from Constitution)

1. **Local-First Architecture**: Privacy-centric, Obsidian as source of truth
2. **Human-in-the-Loop Safety**: Approval thresholds for sensitive actions
3. **Agent Skills First**: All AI functionality as discrete skills
4. **Security & Credential Management**: No plain text secrets
5. **Modular Architecture**: Perception → Reasoning → Action
6. **Observability & Audit Logging**: Structured JSON logs, 90-day retention
7. **Error Recovery & Graceful Degradation**: Retry strategies, watchdog monitoring

### Technology Stack

**Bronze Tier**:
- Python 3.13+ (Watchers, Orchestrator)
- Obsidian (Knowledge base)
- Claude Code (Reasoning engine)
- Watchdog (File system monitoring)

**Silver Tier** (planned):
- Gmail API (Email integration)
- Playwright (WhatsApp automation)
- Node.js (MCP servers)
- LinkedIn API (Social posting)

**Gold Tier** (planned):
- Odoo Community 19+ (Accounting)
- Facebook/Instagram/Twitter APIs
- PM2 (Process management)

## Getting Started

### Prerequisites
- Python 3.13+
- Node.js v24+ LTS
- Obsidian v1.10.6+
- Claude Code (active subscription or free Gemini API)
- Git

### Quick Start (Bronze Tier)

1. **Clone and setup**:
```bash
git clone <your-repo-url>
cd AI-employee/bronze
pip install -r requirements.txt
```

2. **Verify setup**:
```bash
python src/verify_setup.py
```

3. **Start the watcher**:
```bash
python src/orchestrator.py
```

4. **Test with a file**:
```bash
# In another terminal
echo "Test invoice" > dropzone/test.txt
# Wait 5 seconds, then check vault/Needs_Action/
```

5. **Open in Obsidian**:
- Open Obsidian
- "Open folder as vault"
- Select `bronze/vault`

6. **Process with Agent Skills**:
```bash
# From project root
claude "/ai-employee.check"

# Or check status only
claude "/ai-employee.check status"
```

## Development Workflow

### Spec-Driven Development
This project follows Spec-Driven Development principles:

1. **Specify**: Create feature spec in `/specs/<feature>/spec.md`
2. **Plan**: Generate architecture plan in `/specs/<feature>/plan.md`
3. **Tasks**: Break down into tasks in `/specs/<feature>/tasks.md`
4. **Implement**: Build as Agent Skills with tests
5. **Verify**: Test in dry-run mode first
6. **Deploy**: Move to production with monitoring

### Git Workflow
- Bronze tier: `bronze/` directory (complete)
- Silver tier: `silver/` directory (to be created)
- Gold tier: `gold/` directory (to be created)
- Platinum tier: `platinum/` directory (to be created)

Each tier is self-contained with its own:
- Vault structure
- Python code
- Configuration files
- Documentation
- Tests

## Documentation

- **Hackathon Requirements**: `Personal AI Employee Hackathon 0_ Building Autonomous FTEs in 2026.md`
- **Constitution**: `.specify/memory/constitution.md`
- **Bronze Tier**: `bronze/README.md`
- **Quick Start**: `QUICKSTART.md`
- **Prompt History**: `history/prompts/`

## Testing

### Bronze Tier Testing
```bash
cd bronze
python src/verify_setup.py  # 40 automated checks
python src/orchestrator.py  # Start watcher
# Drop test file in dropzone/
# Verify action file created in vault/Needs_Action/
```

### Integration Testing (with Claude Code)
```bash
cd bronze/vault
claude "Check /Needs_Action and process pending tasks"
```

## Submission

- **Form**: https://forms.gle/JR9T1SJq5rmQyGkGA
- **Requirements**: GitHub repo, README, demo video (5-10 min), security disclosure
- **Tier Declaration**: Bronze (complete), Silver (in progress), Gold, or Platinum

## Weekly Research Meetings

- **When**: Wednesdays 10:00 PM
- **Zoom**: Meeting ID 871 8870 7642 | Passcode 744832
- **YouTube**: https://www.youtube.com/@panaversity

## Next Steps

### Option 1: Test Bronze Tier with Claude Code
1. Open `bronze/vault` in Obsidian
2. Start the watcher: `python bronze/src/orchestrator.py`
3. Drop test files in `bronze/dropzone/`
4. Run Claude Code: `cd bronze/vault && claude "Process pending tasks"`
5. Validate workflow end-to-end

### Option 2: Start Silver Tier Implementation
1. Create `silver/` directory structure
2. Implement Gmail Watcher (OAuth2 + Gmail API)
3. Implement WhatsApp Watcher (Playwright)
4. Create Email MCP Server (Node.js)
5. Add HITL approval workflow
6. Implement scheduling

### Option 3: Create Silver Tier Specification
1. Use `/sp.specify` to create detailed spec
2. Plan architecture with `/sp.plan`
3. Generate tasks with `/sp.tasks`
4. Follow Spec-Driven Development workflow

## Support & Resources

- **Claude Code Docs**: https://agentfactory.panaversity.org/docs/AI-Tool-Landscape/claude-code-features-and-workflows
- **Agent Skills**: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- **MCP Introduction**: https://modelcontextprotocol.io/introduction
- **Odoo Docs**: https://www.odoo.com/documentation

## License

MIT License - See LICENSE file for details

---

**Built with**: Claude Code, Obsidian, Python, Node.js
**Hackathon**: Personal AI Employee Hackathon 0
**Current Status**: Bronze Tier Complete ✅
**Version**: 1.0.0 (Bronze)
**Last Updated**: 2026-03-06
