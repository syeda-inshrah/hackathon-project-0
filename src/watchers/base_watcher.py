"""
Base Watcher Class for Personal AI Employee

This abstract base class defines the interface that all watchers must implement.
Watchers are the "perception layer" that monitor external sources and create
actionable files in the Obsidian vault.

Architecture: Perception → Reasoning → Action
"""

import time
import logging
from pathlib import Path
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any, Optional
import os


class BaseWatcher(ABC):
    """
    Abstract base class for all watchers.

    All watchers follow this pattern:
    1. Check for updates from external source
    2. Create .md files in /Needs_Action folder
    3. Log activity
    4. Repeat at configured interval
    """

    def __init__(
        self,
        vault_path: str,
        check_interval: int = 60,
        dry_run: bool = True
    ):
        """
        Initialize base watcher.

        Args:
            vault_path: Path to Obsidian vault
            check_interval: Seconds between checks
            dry_run: If True, log actions without executing
        """
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.logs_path = self.vault_path / 'Logs'
        self.check_interval = check_interval
        self.dry_run = dry_run

        # Setup logging
        self.logger = logging.getLogger(self.__class__.__name__)
        self._setup_logging()

        # Ensure directories exist
        self._ensure_directories()

        # Track processed items to avoid duplicates
        self.processed_ids = set()

    def _setup_logging(self):
        """Configure logging for this watcher."""
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        logging.basicConfig(
            level=logging.INFO,
            format=log_format,
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler(
                    self.logs_path / f'{self.__class__.__name__}.log'
                )
            ]
        )

    def _ensure_directories(self):
        """Create required directories if they don't exist."""
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.logs_path.mkdir(parents=True, exist_ok=True)

    @abstractmethod
    def check_for_updates(self) -> List[Dict[str, Any]]:
        """
        Check external source for new items.

        Returns:
            List of items to process. Each item should be a dict with
            at least an 'id' field for deduplication.
        """
        pass

    @abstractmethod
    def create_action_file(self, item: Dict[str, Any]) -> Optional[Path]:
        """
        Create a .md file in Needs_Action folder.

        Args:
            item: Item data from check_for_updates()

        Returns:
            Path to created file, or None if creation failed
        """
        pass

    def _generate_frontmatter(
        self,
        item_type: str,
        metadata: Dict[str, Any]
    ) -> str:
        """
        Generate YAML frontmatter for action file.

        Args:
            item_type: Type of item (email, whatsapp, file_drop, etc.)
            metadata: Additional metadata fields

        Returns:
            Formatted YAML frontmatter string
        """
        frontmatter = f"""---
type: {item_type}
created: {datetime.now().isoformat()}
status: pending
watcher: {self.__class__.__name__}
"""
        for key, value in metadata.items():
            frontmatter += f"{key}: {value}\n"
        frontmatter += "---\n\n"
        return frontmatter

    def _log_action(
        self,
        action_type: str,
        target: str,
        result: str,
        error: Optional[str] = None
    ):
        """
        Log action to structured JSON log file.

        Args:
            action_type: Type of action (file_created, error, etc.)
            target: Target of action (file path, email, etc.)
            result: Result status (success, failure)
            error: Error message if failed
        """
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "action_type": action_type,
            "actor": self.__class__.__name__,
            "target": target,
            "result": result,
            "dry_run": self.dry_run
        }
        if error:
            log_entry["error"] = error

        # Write to daily log file
        log_file = self.logs_path / f"{datetime.now().strftime('%Y-%m-%d')}.json"

        # Append to log file (create if doesn't exist)
        import json
        try:
            if log_file.exists():
                with open(log_file, 'r') as f:
                    logs = json.load(f)
            else:
                logs = []

            logs.append(log_entry)

            with open(log_file, 'w') as f:
                json.dump(logs, f, indent=2)
        except Exception as e:
            self.logger.error(f"Failed to write log: {e}")

    def run(self):
        """
        Main loop: check for updates and create action files.

        Runs indefinitely until interrupted (Ctrl+C).
        """
        self.logger.info(f'Starting {self.__class__.__name__}')
        self.logger.info(f'Vault path: {self.vault_path}')
        self.logger.info(f'Check interval: {self.check_interval}s')
        self.logger.info(f'Dry run mode: {self.dry_run}')

        try:
            while True:
                try:
                    # Check for new items
                    items = self.check_for_updates()

                    if items:
                        self.logger.info(f'Found {len(items)} new items')

                    # Process each item
                    for item in items:
                        item_id = item.get('id', 'unknown')

                        # Skip if already processed
                        if item_id in self.processed_ids:
                            continue

                        # Create action file
                        if self.dry_run:
                            self.logger.info(
                                f'[DRY RUN] Would create action file for: {item_id}'
                            )
                            self._log_action(
                                'file_create_dry_run',
                                str(item_id),
                                'success'
                            )
                        else:
                            filepath = self.create_action_file(item)
                            if filepath:
                                self.logger.info(f'Created: {filepath}')
                                self._log_action(
                                    'file_created',
                                    str(filepath),
                                    'success'
                                )
                            else:
                                self.logger.warning(
                                    f'Failed to create file for: {item_id}'
                                )
                                self._log_action(
                                    'file_create_failed',
                                    str(item_id),
                                    'failure'
                                )

                        # Mark as processed
                        self.processed_ids.add(item_id)

                except Exception as e:
                    self.logger.error(f'Error in check loop: {e}', exc_info=True)
                    self._log_action(
                        'check_error',
                        'check_for_updates',
                        'failure',
                        str(e)
                    )

                # Wait before next check
                time.sleep(self.check_interval)

        except KeyboardInterrupt:
            self.logger.info(f'Stopping {self.__class__.__name__}')
        except Exception as e:
            self.logger.error(f'Fatal error: {e}', exc_info=True)
            raise

    def test_connection(self) -> bool:
        """
        Test connection to external source.

        Returns:
            True if connection successful, False otherwise
        """
        try:
            items = self.check_for_updates()
            self.logger.info('Connection test successful')
            return True
        except Exception as e:
            self.logger.error(f'Connection test failed: {e}')
            return False
