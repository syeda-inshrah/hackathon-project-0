"""
File System Watcher for Personal AI Employee

Monitors a dropzone folder for new files and creates action items in the vault.
This is the simplest watcher - perfect for Bronze tier.

Use case: Drag and drop files (invoices, documents, images) into the dropzone
and the AI will process them.
"""

from pathlib import Path
from typing import List, Dict, Any, Optional
from datetime import datetime
import shutil
import hashlib
import sys

# Handle both package import and standalone execution
try:
    from .base_watcher import BaseWatcher
except ImportError:
    # Add parent directory to path for standalone execution
    sys.path.insert(0, str(Path(__file__).parent.parent))
    from watchers.base_watcher import BaseWatcher


class FileSystemWatcher(BaseWatcher):
    """
    Watches a dropzone folder for new files.

    When a file is detected:
    1. Copy it to vault/Needs_Action
    2. Create metadata .md file
    3. Move original to processed folder (optional)
    """

    def __init__(
        self,
        vault_path: str,
        dropzone_path: str,
        check_interval: int = 5,
        dry_run: bool = True,
        move_processed: bool = False
    ):
        """
        Initialize filesystem watcher.

        Args:
            vault_path: Path to Obsidian vault
            dropzone_path: Path to folder to monitor
            check_interval: Seconds between checks
            dry_run: If True, log actions without executing
            move_processed: If True, move processed files to archive
        """
        super().__init__(vault_path, check_interval, dry_run)

        self.dropzone_path = Path(dropzone_path)
        self.move_processed = move_processed
        self.processed_folder = self.dropzone_path / '_processed'

        # Ensure dropzone exists
        self.dropzone_path.mkdir(parents=True, exist_ok=True)
        if self.move_processed:
            self.processed_folder.mkdir(parents=True, exist_ok=True)

        self.logger.info(f'Monitoring dropzone: {self.dropzone_path}')

    def _get_file_hash(self, filepath: Path) -> str:
        """
        Calculate SHA256 hash of file for deduplication.

        Args:
            filepath: Path to file

        Returns:
            Hex string of file hash
        """
        sha256_hash = hashlib.sha256()
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()

    def check_for_updates(self) -> List[Dict[str, Any]]:
        """
        Check dropzone for new files.

        Returns:
            List of file metadata dicts
        """
        new_files = []

        try:
            # Get all files in dropzone (not directories)
            for filepath in self.dropzone_path.iterdir():
                # Skip directories and hidden files
                if filepath.is_dir() or filepath.name.startswith('.'):
                    continue

                # Skip processed folder
                if filepath.parent == self.processed_folder:
                    continue

                # Get file metadata
                file_hash = self._get_file_hash(filepath)

                # Use hash as ID for deduplication
                if file_hash not in self.processed_ids:
                    file_info = {
                        'id': file_hash,
                        'name': filepath.name,
                        'path': str(filepath),
                        'size': filepath.stat().st_size,
                        'extension': filepath.suffix,
                        'modified': datetime.fromtimestamp(
                            filepath.stat().st_mtime
                        ).isoformat()
                    }
                    new_files.append(file_info)

        except Exception as e:
            self.logger.error(f'Error scanning dropzone: {e}')

        return new_files

    def create_action_file(self, item: Dict[str, Any]) -> Optional[Path]:
        """
        Create action file for dropped file.

        Args:
            item: File metadata from check_for_updates()

        Returns:
            Path to created metadata file
        """
        try:
            source_path = Path(item['path'])
            file_hash = item['id']

            # Generate safe filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            safe_name = "".join(
                c for c in item['name'] if c.isalnum() or c in (' ', '-', '_', '.')
            ).rstrip()

            # Copy file to Needs_Action
            dest_file = self.needs_action / f"FILE_{timestamp}_{safe_name}"
            shutil.copy2(source_path, dest_file)

            # Create metadata file
            metadata_file = dest_file.with_suffix('.md')

            # Determine file type and suggested actions
            file_type = self._classify_file(item['extension'])
            suggested_actions = self._suggest_actions(file_type, item)

            # Generate frontmatter
            frontmatter = self._generate_frontmatter(
                'file_drop',
                {
                    'original_name': item['name'],
                    'file_size': item['size'],
                    'file_extension': item['extension'],
                    'file_hash': file_hash,
                    'file_type': file_type,
                    'source_path': str(source_path),
                    'vault_path': str(dest_file),
                    'priority': self._determine_priority(file_type)
                }
            )

            # Create content
            content = f"""{frontmatter}
## File Dropped for Processing

**Original Name**: {item['name']}
**Size**: {self._format_size(item['size'])}
**Type**: {file_type}
**Received**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## File Location

The file has been copied to:
```
{dest_file}
```

## Suggested Actions

{suggested_actions}

## Processing Instructions

Claude Code should:
1. Analyze the file type and content
2. Determine the appropriate action based on Company_Handbook.md rules
3. Create a plan in /Plans if multi-step processing needed
4. Execute or request approval as appropriate
5. Move this file to /Done when complete

---
*Created by FileSystemWatcher*
"""

            # Write metadata file
            metadata_file.write_text(content, encoding='utf-8')

            # Move original if configured
            if self.move_processed:
                processed_path = self.processed_folder / source_path.name
                shutil.move(str(source_path), str(processed_path))
                self.logger.info(f'Moved original to: {processed_path}')

            return metadata_file

        except Exception as e:
            self.logger.error(f'Error creating action file: {e}', exc_info=True)
            return None

    def _classify_file(self, extension: str) -> str:
        """
        Classify file type based on extension.

        Args:
            extension: File extension (e.g., '.pdf', '.jpg')

        Returns:
            Human-readable file type
        """
        extension = extension.lower()

        classifications = {
            '.pdf': 'PDF Document',
            '.doc': 'Word Document',
            '.docx': 'Word Document',
            '.xls': 'Excel Spreadsheet',
            '.xlsx': 'Excel Spreadsheet',
            '.csv': 'CSV Data',
            '.txt': 'Text File',
            '.md': 'Markdown Document',
            '.jpg': 'Image (JPEG)',
            '.jpeg': 'Image (JPEG)',
            '.png': 'Image (PNG)',
            '.gif': 'Image (GIF)',
            '.zip': 'Archive (ZIP)',
            '.rar': 'Archive (RAR)',
            '.json': 'JSON Data',
            '.xml': 'XML Data',
            '.html': 'HTML Document',
            '.py': 'Python Script',
            '.js': 'JavaScript File',
        }

        return classifications.get(extension, f'Unknown ({extension})')

    def _suggest_actions(self, file_type: str, item: Dict[str, Any]) -> str:
        """
        Suggest actions based on file type.

        Args:
            file_type: Classified file type
            item: File metadata

        Returns:
            Markdown formatted action suggestions
        """
        suggestions = []

        if 'PDF' in file_type or 'Document' in file_type:
            suggestions.append('- [ ] Extract text and analyze content')
            suggestions.append('- [ ] Check if this is an invoice or receipt')
            suggestions.append('- [ ] File in appropriate folder')

        elif 'Spreadsheet' in file_type or 'CSV' in file_type:
            suggestions.append('- [ ] Import data for analysis')
            suggestions.append('- [ ] Check if this is financial data')
            suggestions.append('- [ ] Update accounting records if applicable')

        elif 'Image' in file_type:
            suggestions.append('- [ ] Analyze image content')
            suggestions.append('- [ ] Check if OCR is needed')
            suggestions.append('- [ ] Determine if this is a receipt or document scan')

        elif 'Archive' in file_type:
            suggestions.append('- [ ] Extract and analyze contents')
            suggestions.append('- [ ] Process individual files')

        else:
            suggestions.append('- [ ] Analyze file content')
            suggestions.append('- [ ] Determine appropriate action')

        suggestions.append('- [ ] Log processing result')
        suggestions.append('- [ ] Move to /Done when complete')

        return '\n'.join(suggestions)

    def _determine_priority(self, file_type: str) -> str:
        """
        Determine priority based on file type.

        Args:
            file_type: Classified file type

        Returns:
            Priority level (P0, P1, P2, P3)
        """
        # Invoices and financial documents are high priority
        if 'invoice' in file_type.lower() or 'receipt' in file_type.lower():
            return 'P1'

        # Data files are medium priority
        if any(t in file_type for t in ['Spreadsheet', 'CSV', 'JSON']):
            return 'P2'

        # Everything else is low priority
        return 'P3'

    def _format_size(self, size_bytes: int) -> str:
        """
        Format file size in human-readable format.

        Args:
            size_bytes: Size in bytes

        Returns:
            Formatted size string (e.g., "1.5 MB")
        """
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} TB"


def main():
    """
    Main entry point for running filesystem watcher standalone.
    """
    import os
    from dotenv import load_dotenv

    # Load environment variables
    load_dotenv()

    # Bronze tier defaults (uses root vault)
    bronze_root = Path(__file__).parent.parent.parent  # bronze/
    project_root = bronze_root.parent  # AI-employee/
    vault_path = os.getenv('VAULT_PATH', str(project_root / 'vault'))
    dropzone_path = os.getenv('DROPZONE_PATH', str(bronze_root / 'dropzone'))
    check_interval = int(os.getenv('FILESYSTEM_CHECK_INTERVAL', '5'))
    dry_run = os.getenv('DRY_RUN', 'true').lower() == 'true'

    # Create and run watcher
    watcher = FileSystemWatcher(
        vault_path=vault_path,
        dropzone_path=dropzone_path,
        check_interval=check_interval,
        dry_run=dry_run,
        move_processed=True
    )

    # Test connection
    if watcher.test_connection():
        print(f'[OK] FileSystemWatcher initialized successfully')
        print(f'[MONITORING] {dropzone_path}')
        print(f'[INTERVAL] Check every {check_interval}s')
        print(f'[DRY RUN] {dry_run}')
        print('\nPress Ctrl+C to stop...\n')

        # Run watcher
        watcher.run()
    else:
        print('[ERROR] Failed to initialize watcher')
        exit(1)


if __name__ == '__main__':
    main()
