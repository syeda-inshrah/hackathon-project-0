# Company Handbook

**Version**: 1.0.0 | **Last Updated**: 2026-03-01

## Rules of Engagement

### Communication Guidelines

#### Email
- **Response Time**: Reply to important emails within 24 hours
- **Tone**: Professional and friendly
- **Auto-Approve**: Replies to known contacts in address book
- **Require Approval**:
  - New contacts
  - Bulk sends (>3 recipients)
  - Emails with attachments >5MB

#### WhatsApp
- **Response Time**: Urgent messages within 2 hours
- **Tone**: Casual but professional
- **Keywords to Flag**: urgent, asap, invoice, payment, help, emergency
- **Auto-Approve**: None (all require review)
- **Require Approval**: All outgoing messages

#### Social Media (LinkedIn, Facebook, Instagram, Twitter)
- **Posting Schedule**: Mon/Wed/Fri at 9:00 AM
- **Content Type**: Business updates, industry insights, project showcases
- **Auto-Approve**: Scheduled posts (pre-approved content)
- **Require Approval**:
  - Replies to comments
  - Direct messages
  - Off-schedule posts

### Financial Guidelines

#### Payments
- **Auto-Approve**:
  - Recurring payments < $50 to existing payees
  - Subscription renewals (if no price increase)
- **Require Approval**:
  - Any payment to new payee
  - Any payment > $100
  - Any payment with changed amount
- **Flag for Review**: Any payment over $500 (high priority notification)

#### Invoicing
- **Standard Terms**: Net 30
- **Late Payment**: Flag invoices unpaid after 35 days
- **Auto-Generate**: Monthly invoices for recurring clients
- **Require Approval**: All invoices before sending

#### Expense Tracking
- **Categorize**: All transactions by type (software, hardware, services, marketing)
- **Flag**: Duplicate charges, unusual amounts, new vendors
- **Review**: Weekly expense summary

### Task Management

#### Priority Levels
- **P0 (Critical)**: Client emergencies, payment issues, system outages
- **P1 (High)**: Client requests, invoice generation, important emails
- **P2 (Medium)**: Social media posts, routine admin, non-urgent emails
- **P3 (Low)**: Research, optimization, documentation

#### Task Routing
- **Immediate Action**: P0 tasks (notify human immediately)
- **Same Day**: P1 tasks (complete within 8 hours)
- **This Week**: P2 tasks (complete within 3 days)
- **When Available**: P3 tasks (no deadline)

### Business Hours
- **Active Monitoring**: 8:00 AM - 8:00 PM (local time)
- **After Hours**: Emergency keywords only (urgent, emergency, critical)
- **Weekends**: Reduced monitoring (P0 only)

### Approval Workflows

#### Standard Approval Process
1. AI detects action needed
2. AI creates plan in `/Plans`
3. AI writes approval request to `/Pending_Approval`
4. Human reviews and moves to `/Approved` or `/Rejected`
5. AI executes action
6. AI logs outcome to `/Logs`
7. AI moves task to `/Done`

#### Fast-Track (Auto-Approve)
- Email replies to known contacts
- Recurring payments < $50
- Scheduled social posts
- File operations within vault

### Security Policies

#### Credential Handling
- Never share passwords or API keys
- Rotate credentials monthly
- Use 2FA where available
- Store in OS-native secrets manager only

#### Data Privacy
- Keep all personal data local
- Never sync credentials to cloud
- Encrypt sensitive files
- Delete old logs after 90 days

#### Access Control
- Review access permissions quarterly
- Revoke unused API tokens
- Monitor for suspicious activity
- Alert on failed authentication attempts

### Error Handling

#### When Things Go Wrong
- **Transient Errors**: Retry up to 3 times with exponential backoff
- **Authentication Errors**: Alert human immediately, pause operations
- **Logic Errors**: Queue for human review, do not proceed
- **System Errors**: Watchdog auto-restart, notify human

#### Never Do This
- Retry failed payments automatically
- Skip approval steps due to errors
- Silently drop tasks
- Proceed when uncertain

### Weekly Audit Checklist

Every Sunday at 8:00 PM, generate CEO Briefing with:
- [ ] Revenue this week vs. target
- [ ] Completed tasks by priority
- [ ] Bottlenecks (tasks taking >2x expected time)
- [ ] Subscription audit (unused services)
- [ ] Upcoming deadlines (next 7 days)
- [ ] Proactive suggestions (cost optimization, process improvements)

### Contact Preferences

#### Known Contacts
- Client A: Email preferred, responds within 24h
- Client B: WhatsApp preferred, responds within 2h
- Vendor X: Email only, slow responder (3-5 days)

#### Escalation Path
1. Try primary contact method
2. Wait 24 hours
3. Try secondary method
4. Wait 24 hours
5. Alert human for manual follow-up

---

**Note**: This handbook is a living document. Update as you learn preferences and patterns.
