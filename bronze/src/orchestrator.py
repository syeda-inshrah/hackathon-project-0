"""
Simple Orchestrator for Personal AI Employee (Bronze Tier)

This orchestrator manages the file system watcher and provides a simple
interface for starting/stopping the AI Employee.

For Silver/Gold tiers, this will be expanded to manage multiple watchers,
scheduling, and Claude Code integration.
"""

import os
import sys
import signal
import logging
from pathlib import Path
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from watchers.filesystem_watcher import FileSystemWatcher


class Orchestrator:
    """
    Simple orchestrator for Bronze tier.

    Manages:
    - File system watcher
    - Graceful shutdown
    - Basic logging
    """

    def __init__(self):
        """Initialize orchestrator."""
        # Load environment variables
        load_dotenv()

        # Setup logging
        self._setup_logging()

        # Configuration (Bronze tier defaults - uses root vault)
        bronze_root = Path(__file__).parent.parent  # bronze/
        project_root = bronze_root.parent  # AI-employee/
        self.vault_path = os.getenv('VAULT_PATH', str(project_root / 'vault'))
        self.dropzone_path = os.getenv('DROPZONE_PATH', str(bronze_root / 'dropzone'))
        self.check_interval = int(os.getenv('FILESYSTEM_CHECK_INTERVAL', '5'))
        self.dry_run = os.getenv('DRY_RUN', 'true').lower() == 'true'

        # Watchers
        self.watchers = []
        self.running = False

        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)

        self.logger.info('Orchestrator initialized')

    def _setup_logging(self):
        """Configure logging."""
        log_level = os.getenv('LOG_LEVEL', 'INFO')
        logging.basicConfig(
            level=getattr(logging, log_level),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('orchestrator.log')
            ]
        )
        self.logger = logging.getLogger('Orchestrator')

    def _signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        self.logger.info(f'Received signal {signum}, shutting down...')
        self.stop()
        sys.exit(0)

    def start(self):
        """Start all watchers."""
        self.logger.info('Starting Personal AI Employee...')
        self.logger.info(f'Vault: {self.vault_path}')
        self.logger.info(f'Dry run mode: {self.dry_run}')

        # Create file system watcher
        fs_watcher = FileSystemWatcher(
            vault_path=self.vault_path,
            dropzone_path=self.dropzone_path,
            check_interval=self.check_interval,
            dry_run=self.dry_run,
            move_processed=True
        )

        # Test connection
        if not fs_watcher.test_connection():
            self.logger.error('Failed to initialize FileSystemWatcher')
            return False

        self.watchers.append(fs_watcher)
        self.running = True

        # Print status
        self._print_status()

        # Run watcher (blocking)
        try:
            fs_watcher.run()
        except KeyboardInterrupt:
            self.logger.info('Interrupted by user')
            self.stop()

        return True

    def stop(self):
        """Stop all watchers."""
        self.logger.info('Stopping all watchers...')
        self.running = False
        # Watchers will stop on their own (KeyboardInterrupt)
        self.logger.info('Orchestrator stopped')

    def _print_status(self):
        """Print current status."""
        print('\n' + '='*60)
        print('[BRONZE TIER] Personal AI Employee')
        print('='*60)
        print(f'\n[STATUS]')
        print(f'  * Vault: {self.vault_path}')
        print(f'  * Dropzone: {self.dropzone_path}')
        print(f'  * Check interval: {self.check_interval}s')
        print(f'  * Dry run: {self.dry_run}')
        print(f'  * Active watchers: {len(self.watchers)}')
        print(f'\n[MONITORING]')
        print(f'  * FileSystemWatcher: [RUNNING]')
        print(f'\n[NEXT STEPS]')
        print(f'  1. Drop files into: {self.dropzone_path}')
        print(f'  2. Check vault/Needs_Action for new tasks')
        print(f'  3. Run Claude Code to process tasks')
        print(f'\n[CONTROL] Press Ctrl+C to stop\n')
        print('='*60 + '\n')


def main():
    """Main entry point."""
    orchestrator = Orchestrator()

    try:
        orchestrator.start()
    except Exception as e:
        logging.error(f'Fatal error: {e}', exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
