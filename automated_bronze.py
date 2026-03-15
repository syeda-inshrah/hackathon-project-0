#!/usr/bin/env python3
"""
Fully Automated Bronze Tier - Personal AI Employee
Run this script for complete automation - no manual intervention needed.

Usage:
    python automated_bronze.py

Press Ctrl+C to stop.
"""

import os
import time
import hashlib
import shutil
import json
import re
from pathlib import Path
from datetime import datetime

# Configuration
DROPZONE = Path("bronze/dropzone")
VAULT = Path("vault")
NEEDS_ACTION = VAULT / "Needs_Action"
PENDING_APPROVAL = VAULT / "Pending_Approval"
APPROVED = VAULT / "Approved"
DONE = VAULT / "Done"
LOGS = VAULT / "Logs"
DASHBOARD = VAULT / "Dashboard.md"

CHECK_INTERVAL = 5  # seconds
PROCESSED_DIR = DROPZONE / "_processed"

# Approval thresholds from Company Handbook
AUTO_APPROVE_THRESHOLD = 100  # Auto-approve payments <= $100
MANUAL_APPROVE_THRESHOLD = 500  # Flag payments > $500 as high priority

# Create directories
for directory in [PROCESSED_DIR, NEEDS_ACTION, PENDING_APPROVAL, APPROVED, DONE, LOGS]:
    directory.mkdir(parents=True, exist_ok=True)

# Track processed files
processed_files = set()
stats = {
    "files_processed": 0,
    "auto_approved": 0,
    "manual_approved": 0,
    "actions_executed": 0,
    "start_time": datetime.now()
}

def get_file_hash(filepath):
    """Calculate SHA256 hash of file."""
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def get_file_type(extension):
    """Get human-readable file type."""
    types = {
        '.txt': 'Text File',
        '.pdf': 'PDF Document',
        '.doc': 'Word Document',
        '.docx': 'Word Document',
        '.xls': 'Excel Spreadsheet',
        '.xlsx': 'Excel Spreadsheet',
        '.csv': 'CSV File',
        '.jpg': 'Image',
        '.jpeg': 'Image',
        '.png': 'Image',
        '.gif': 'Image',
    }
    return types.get(extension.lower(), 'Unknown File')

def extract_amount_from_filename(filename):
    """Extract dollar amount from filename (e.g., invoice-1500.txt -> 1500)."""
    match = re.search(r'(\d+)', filename)
    if match:
        return int(match.group(1))
    return 0

def analyze_file(filepath):
    """Analyze file and determine action based on Company Handbook rules."""
    filename = filepath.name.lower()
    amount = extract_amount_from_filename(filename)

    # Determine file category
    if 'invoice' in filename or 'payment' in filename or 'bill' in filename:
        category = 'payment'
        priority = 'P1' if amount > MANUAL_APPROVE_THRESHOLD else 'P2' if amount > AUTO_APPROVE_THRESHOLD else 'P3'

        # Apply approval rules
        if amount <= AUTO_APPROVE_THRESHOLD:
            decision = 'auto_approve'
            reason = f'Payment amount ${amount} is within auto-approval threshold (<=${AUTO_APPROVE_THRESHOLD})'
        else:
            decision = 'require_approval'
            reason = f'Payment amount ${amount} exceeds auto-approval threshold (>${AUTO_APPROVE_THRESHOLD}) - requires manual approval'

    elif 'email' in filename or 'message' in filename:
        category = 'email'
        priority = 'P2'
        decision = 'auto_approve'
        reason = 'Email response - auto-approved for testing'

    else:
        category = 'general'
        priority = 'P3'
        decision = 'auto_approve'
        reason = 'General file - auto-approved for testing'

    return {
        'category': category,
        'priority': priority,
        'decision': decision,
        'reason': reason,
        'amount': amount if category == 'payment' else None
    }

def log_action(action_type, details):
    """Log action to audit trail."""
    log_file = LOGS / f"{datetime.now().strftime('%Y-%m-%d')}-automated.json"

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "action": action_type,
        **details
    }

    # Append to log file
    logs = []
    if log_file.exists():
        with open(log_file, 'r', encoding='utf-8') as f:
            try:
                logs = json.load(f)
            except:
                logs = []

    logs.append(log_entry)

    with open(log_file, 'w', encoding='utf-8') as f:
        json.dump(logs, f, indent=2)

def process_dropzone_file(filepath):
    """Process a new file from dropzone."""
    try:
        print(f"\n{'='*60}")
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Processing: {filepath.name}")
        print(f"{'='*60}")

        # Get file info
        file_hash = get_file_hash(filepath)
        file_size = filepath.stat().st_size
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Analyze file
        analysis = analyze_file(filepath)

        print(f"  Category: {analysis['category']}")
        print(f"  Priority: {analysis['priority']}")
        if analysis['amount']:
            print(f"  Amount: ${analysis['amount']}")
        print(f"  Decision: {analysis['decision']}")
        print(f"  Reason: {analysis['reason']}")

        # Create new filename
        new_name = f"FILE_{timestamp}_{filepath.stem}"

        # Copy file to vault
        vault_file = NEEDS_ACTION / f"{new_name}{filepath.suffix}"
        shutil.copy2(filepath, vault_file)

        # Create metadata file
        metadata_file = NEEDS_ACTION / f"{new_name}.md"
        metadata_content = f"""---
type: file_drop
created: {datetime.now().isoformat()}
status: processing
watcher: AutomatedBronze
original_name: {filepath.name}
file_size: {file_size}
file_extension: {filepath.suffix}
file_hash: {file_hash}
file_type: {get_file_type(filepath.suffix)}
category: {analysis['category']}
priority: {analysis['priority']}
decision: {analysis['decision']}
amount: {analysis['amount'] if analysis['amount'] else 'N/A'}
---

## File Dropped for Processing

**Original Name**: {filepath.name}
**Size**: {file_size / 1024:.1f} KB
**Type**: {get_file_type(filepath.suffix)}
**Category**: {analysis['category']}
**Received**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Analysis Result

**Decision**: {analysis['decision']}
**Reason**: {analysis['reason']}
**Priority**: {analysis['priority']}
{f"**Amount**: ${analysis['amount']}" if analysis['amount'] else ""}

## Processing Status

This file is being processed automatically by the Bronze Tier automation script.

---
*Created by AutomatedBronze*
"""

        with open(metadata_file, 'w', encoding='utf-8') as f:
            f.write(metadata_content)

        # Log the file drop
        log_action("file_dropped", {
            "file": filepath.name,
            "vault_file": str(vault_file),
            "category": analysis['category'],
            "priority": analysis['priority'],
            "amount": analysis['amount'],
            "status": "processing"
        })

        # Move original to processed
        processed_file = PROCESSED_DIR / filepath.name
        shutil.move(str(filepath), str(processed_file))

        stats["files_processed"] += 1

        print(f"  [OK] Created: {vault_file.name}")
        print(f"  [OK] Metadata: {metadata_file.name}")
        print(f"  [OK] Archived: {processed_file.name}")

        # Immediately process the action
        process_action(metadata_file, analysis)

        return file_hash

    except Exception as e:
        print(f"  [ERROR] Error processing {filepath.name}: {e}")
        log_action("error", {
            "file": filepath.name,
            "error": str(e),
            "status": "failed"
        })
        return None

def process_action(metadata_file, analysis):
    """Process the action based on analysis."""
    try:
        if analysis['decision'] == 'auto_approve':
            print(f"\n  -> Auto-approving action...")

            # Execute the action immediately
            execute_action(metadata_file, analysis)

            stats["auto_approved"] += 1

        else:
            # Move to pending approval (shouldn't happen in testing mode)
            approval_file = PENDING_APPROVAL / metadata_file.name
            shutil.move(str(metadata_file), str(approval_file))

            print(f"  -> Moved to Pending_Approval (requires manual review)")

            log_action("approval_required", {
                "file": metadata_file.name,
                "category": analysis['category'],
                "amount": analysis['amount'],
                "status": "pending"
            })

    except Exception as e:
        print(f"  [ERROR] Error processing action: {e}")
        log_action("error", {
            "file": metadata_file.name,
            "error": str(e),
            "status": "failed"
        })

def execute_action(metadata_file, analysis):
    """Execute the approved action."""
    try:
        print(f"  -> Executing action...")

        # Read metadata
        with open(metadata_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Create execution record
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        execution_file = DONE / f"EXECUTED_{timestamp}_{metadata_file.stem}.md"

        execution_content = f"""{content}

## Execution Record

**Executed**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
**Status**: Completed
**Mode**: Automated (Bronze Tier Testing)

### Action Taken

"""

        if analysis['category'] == 'payment':
            execution_content += f"""**Payment Instructions**:
- Amount: ${analysis['amount']}
- Status: Ready for manual execution
- Instructions: Log into banking system and process payment

**Note**: Bronze tier provides instructions only. Actual payment execution requires manual action.
"""
        elif analysis['category'] == 'email':
            execution_content += f"""**Email Response**:
- Status: Draft created
- Instructions: Review and send email manually

**Note**: Bronze tier provides draft only. Actual email sending requires manual action.
"""
        else:
            execution_content += f"""**General Action**:
- Status: Processed
- Instructions: File has been analyzed and logged

**Note**: No further action required.
"""

        execution_content += f"""

---
*Executed by AutomatedBronze at {datetime.now().isoformat()}*
"""

        with open(execution_file, 'w', encoding='utf-8') as f:
            f.write(execution_content)

        # Remove from Needs_Action
        if metadata_file.exists():
            metadata_file.unlink()

        # Also remove the actual file if it exists
        actual_file = metadata_file.parent / f"{metadata_file.stem}{Path(content.split('file_extension: ')[1].split()[0]).suffix}"
        if actual_file.exists():
            done_file = DONE / actual_file.name
            shutil.move(str(actual_file), str(done_file))

        stats["actions_executed"] += 1

        print(f"  [OK] Action executed: {execution_file.name}")

        log_action("action_executed", {
            "file": metadata_file.name,
            "category": analysis['category'],
            "amount": analysis['amount'],
            "execution_file": str(execution_file),
            "status": "completed"
        })

    except Exception as e:
        print(f"  [ERROR] Error executing action: {e}")
        log_action("error", {
            "file": metadata_file.name,
            "error": str(e),
            "status": "failed"
        })

def update_dashboard():
    """Update the dashboard with current stats."""
    try:
        uptime = datetime.now() - stats["start_time"]
        hours = int(uptime.total_seconds() // 3600)
        minutes = int((uptime.total_seconds() % 3600) // 60)

        dashboard_content = f"""# AI Employee Dashboard

**Last Updated**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## System Status
- 🟢 Automated Bronze Tier: Running
- 🟢 File System Watcher: Active
- 🟢 Auto-Processing: Enabled
- 🟢 Auto-Approval: Enabled (Testing Mode)

## Session Statistics
**Uptime**: {hours}h {minutes}m
**Files Processed**: {stats["files_processed"]}
**Auto-Approved**: {stats["auto_approved"]}
**Actions Executed**: {stats["actions_executed"]}

## Today's Summary
**Date**: {datetime.now().strftime("%Y-%m-%d")}

### Completed Actions
- Processed {stats["files_processed"]} file(s) from dropzone
- Auto-approved {stats["auto_approved"]} action(s)
- Executed {stats["actions_executed"]} action(s)

## Recent Activity
"""

        # Add recent log entries
        log_file = LOGS / f"{datetime.now().strftime('%Y-%m-%d')}-automated.json"
        if log_file.exists():
            with open(log_file, 'r', encoding='utf-8') as f:
                try:
                    logs = json.load(f)
                    recent_logs = logs[-5:]  # Last 5 entries
                    for log in reversed(recent_logs):
                        timestamp = datetime.fromisoformat(log['timestamp']).strftime("%H:%M:%S")
                        action = log['action']
                        dashboard_content += f"- [{timestamp}] {action}\n"
                except:
                    pass

        dashboard_content += f"""

## Automation Status

✅ **Fully Automated**: This Bronze tier instance is running in full automation mode for testing.

**Features**:
- Automatic file detection (every {CHECK_INTERVAL}s)
- Automatic file analysis
- Automatic approval (testing mode)
- Automatic action execution
- Automatic logging
- Automatic dashboard updates

**Note**: This is a testing configuration. Production Bronze tier uses human-in-the-loop approval workflow.

---
*Generated by AutomatedBronze v1.0*
"""

        with open(DASHBOARD, 'w', encoding='utf-8') as f:
            f.write(dashboard_content)

    except Exception as e:
        print(f"  [ERROR] Error updating dashboard: {e}")

def watch_and_process():
    """Main automation loop."""
    print("=" * 60)
    print("AUTOMATED BRONZE TIER - Personal AI Employee")
    print("=" * 60)
    print()
    print(f"Monitoring: {DROPZONE.absolute()}")
    print(f"Vault: {VAULT.absolute()}")
    print(f"Check interval: {CHECK_INTERVAL} seconds")
    print()
    print("[AUTOMATION] FULL AUTOMATION ENABLED")
    print("   - Auto-detection: ON")
    print("   - Auto-processing: ON")
    print("   - Auto-approval: ON (testing mode)")
    print("   - Auto-execution: ON")
    print()
    print("Press Ctrl+C to stop")
    print("=" * 60)
    print()

    try:
        while True:
            # Check dropzone for new files
            files = [f for f in DROPZONE.iterdir()
                    if f.is_file()
                    and not f.name.startswith('.')
                    and f.name != 'QUICK_TEST.bat']

            new_files = [f for f in files if f.name not in processed_files]

            if new_files:
                print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Found {len(new_files)} new file(s) in dropzone")
                for file in new_files:
                    file_hash = process_dropzone_file(file)
                    if file_hash:
                        processed_files.add(file.name)

                # Update dashboard after processing
                update_dashboard()
                print(f"\n[OK] Dashboard updated")

            # Check Approved folder for manually approved items
            approved_files = [f for f in APPROVED.iterdir()
                            if f.is_file()
                            and f.name.endswith('.md')
                            and not f.name.startswith('.')]

            if approved_files:
                print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Found {len(approved_files)} approved file(s)")
                for approved_file in approved_files:
                    # Read the metadata to get analysis info
                    with open(approved_file, 'r', encoding='utf-8') as f:
                        content = f.read()

                    # Extract category and amount from metadata
                    category = 'general'
                    amount = None
                    if 'category: payment' in content:
                        category = 'payment'
                    if 'amount: ' in content:
                        amount_line = [line for line in content.split('\n') if line.startswith('amount: ')][0]
                        try:
                            amount = int(amount_line.split(': ')[1])
                        except:
                            amount = None

                    analysis = {
                        'category': category,
                        'amount': amount,
                        'decision': 'approved',
                        'priority': 'P1'
                    }

                    print(f"\n  Processing approved: {approved_file.name}")
                    execute_action(approved_file, analysis)

                # Update dashboard after execution
                update_dashboard()
                print(f"\n[OK] Dashboard updated")

            # Wait before next check
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("Automation stopped by user")
        print()
        print("Final Statistics:")
        print(f"  Files Processed: {stats['files_processed']}")
        print(f"  Auto-Approved: {stats['auto_approved']}")
        print(f"  Actions Executed: {stats['actions_executed']}")
        print("=" * 60)

if __name__ == "__main__":
    # Check if we're in the right directory
    if not DROPZONE.exists():
        print("Error: bronze/dropzone/ not found!")
        print("Please run this script from the project root: D:\\AI-employee\\")
        exit(1)

    if not VAULT.exists():
        print("Error: vault/ not found!")
        print("Please run this script from the project root: D:\\AI-employee\\")
        exit(1)

    # Start automation
    watch_and_process()
