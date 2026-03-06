#!/usr/bin/env python3
"""
Simple FileSystem Watcher for Bronze Tier
Run this script to monitor the dropzone folder for new files.

Usage:
    python simple_watcher.py

Press Ctrl+C to stop.
"""

import os
import time
import hashlib
import shutil
from pathlib import Path
from datetime import datetime

# Configuration
DROPZONE = Path("bronze/dropzone")
VAULT = Path("vault/Needs_Action")
CHECK_INTERVAL = 5  # seconds
PROCESSED_DIR = DROPZONE / "_processed"

# Create directories if they don't exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
VAULT.mkdir(parents=True, exist_ok=True)

# Track processed files
processed_files = set()

def get_file_hash(filepath):
    """Calculate SHA256 hash of file."""
    sha256 = hashlib.sha256()
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(4096), b''):
            sha256.update(chunk)
    return sha256.hexdigest()

def process_file(filepath):
    """Process a new file from dropzone."""
    try:
        # Get file info
        file_hash = get_file_hash(filepath)
        file_size = filepath.stat().st_size
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Create new filename
        new_name = f"FILE_{timestamp}_{filepath.stem}"

        # Copy file to vault
        vault_file = VAULT / f"{new_name}{filepath.suffix}"
        shutil.copy2(filepath, vault_file)

        # Create metadata file
        metadata_file = VAULT / f"{new_name}.md"
        metadata_content = f"""---
type: file_drop
created: {datetime.now().isoformat()}
status: pending
watcher: SimpleWatcher
original_name: {filepath.name}
file_size: {file_size}
file_extension: {filepath.suffix}
file_hash: {file_hash}
file_type: {get_file_type(filepath.suffix)}
source_path: {filepath.absolute()}
vault_path: {vault_file.absolute()}
priority: P3
---

## File Dropped for Processing

**Original Name**: {filepath.name}
**Size**: {file_size / 1024:.1f} KB
**Type**: {get_file_type(filepath.suffix)}
**Received**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## File Location

The file has been copied to:
```
{vault_file.absolute()}
```

## Suggested Actions

- [ ] Analyze file content
- [ ] Determine appropriate action
- [ ] Log processing result
- [ ] Move to /Done when complete

## Processing Instructions

Claude Code should:
1. Analyze the file type and content
2. Determine the appropriate action based on Company_Handbook.md rules
3. Create a plan in /Plans if multi-step processing needed
4. Execute or request approval as appropriate
5. Move this file to /Done when complete

---
*Created by SimpleWatcher*
"""

        with open(metadata_file, 'w', encoding='utf-8') as f:
            f.write(metadata_content)

        # Move original to processed
        processed_file = PROCESSED_DIR / filepath.name
        shutil.move(str(filepath), str(processed_file))

        print(f"✓ Processed: {filepath.name}")
        print(f"  → Created: {vault_file.name}")
        print(f"  → Metadata: {metadata_file.name}")
        print(f"  → Archived: {processed_file.name}")
        print()

        return file_hash

    except Exception as e:
        print(f"✗ Error processing {filepath.name}: {e}")
        return None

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

def watch_dropzone():
    """Main watcher loop."""
    print("=" * 60)
    print("Simple FileSystem Watcher - Bronze Tier")
    print("=" * 60)
    print()
    print(f"Monitoring: {DROPZONE.absolute()}")
    print(f"Vault: {VAULT.absolute()}")
    print(f"Check interval: {CHECK_INTERVAL} seconds")
    print()
    print("Press Ctrl+C to stop")
    print("=" * 60)
    print()

    try:
        while True:
            # Get all files in dropzone (excluding directories and hidden files)
            files = [f for f in DROPZONE.iterdir()
                    if f.is_file()
                    and not f.name.startswith('.')
                    and f.name != 'QUICK_TEST.bat']

            # Process new files
            new_files = [f for f in files if f.name not in processed_files]

            if new_files:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Found {len(new_files)} new file(s)")
                for file in new_files:
                    file_hash = process_file(file)
                    if file_hash:
                        processed_files.add(file.name)

            # Wait before next check
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("Watcher stopped by user")
        print("=" * 60)

if __name__ == "__main__":
    # Check if we're in the right directory
    if not DROPZONE.exists():
        print("Error: bronze/dropzone/ not found!")
        print("Please run this script from the project root: D:\\AI-employee\\")
        exit(1)

    if not VAULT.parent.exists():
        print("Error: vault/ not found!")
        print("Please run this script from the project root: D:\\AI-employee\\")
        exit(1)

    # Start watching
    watch_dropzone()
