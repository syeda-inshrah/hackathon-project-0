"""
Setup Verification Script for Personal AI Employee

Run this script to verify your Bronze tier setup is complete and working.
"""

import os
import sys
from pathlib import Path
from typing import List, Tuple


class SetupVerifier:
    """Verify Bronze tier setup is complete."""

    def __init__(self):
        self.bronze_root = Path(__file__).parent.parent  # bronze/
        self.project_root = self.bronze_root.parent  # AI-employee/
        self.checks_passed = 0
        self.checks_failed = 0
        self.warnings = []

    def check(self, name: str, condition: bool, error_msg: str = "") -> bool:
        """
        Run a check and print result.

        Args:
            name: Check name
            condition: True if check passed
            error_msg: Error message if check failed

        Returns:
            True if check passed
        """
        if condition:
            print(f"[PASS] {name}")
            self.checks_passed += 1
            return True
        else:
            print(f"[FAIL] {name}")
            if error_msg:
                print(f"   -> {error_msg}")
            self.checks_failed += 1
            return False

    def warn(self, message: str):
        """Add a warning."""
        print(f"[WARN] {message}")
        self.warnings.append(message)

    def verify_directory_structure(self) -> bool:
        """Verify all required directories exist."""
        print("\n[DIRECTORIES] Checking directory structure...")

        # Vault directories (at project root - shared across tiers)
        vault_dirs = [
            "vault",
            "vault/Needs_Action",
            "vault/Plans",
            "vault/Done",
            "vault/Logs",
            "vault/Pending_Approval",
            "vault/Approved",
            "vault/Rejected",
            "vault/Accounting",
            "vault/Briefings",
            "vault/Invoices",
        ]

        # Bronze tier directories (at bronze root)
        bronze_dirs = [
            "src",
            "src/watchers",
            "src/mcp_servers",
            "src/utils",
            "dropzone",
        ]

        # Shared directories (at project root)
        shared_dirs = [
            ".specify",
            ".specify/memory",
            "history",
            "history/prompts",
        ]

        all_exist = True

        # Check vault directories at project root
        for dir_path in vault_dirs:
            full_path = self.project_root / dir_path
            exists = full_path.exists() and full_path.is_dir()
            self.check(
                f"Vault directory: {dir_path}",
                exists,
                f"Create with: mkdir -p {self.project_root / dir_path}"
            )
            all_exist = all_exist and exists

        # Check bronze tier directories
        for dir_path in bronze_dirs:
            full_path = self.bronze_root / dir_path
            exists = full_path.exists() and full_path.is_dir()
            self.check(
                f"Bronze directory: {dir_path}",
                exists,
                f"Create with: mkdir -p {self.bronze_root / dir_path}"
            )
            all_exist = all_exist and exists

        # Check shared directories at project root
        for dir_path in shared_dirs:
            full_path = self.project_root / dir_path
            exists = full_path.exists() and full_path.is_dir()
            self.check(
                f"Shared directory: {dir_path}",
                exists,
                f"Create with: mkdir -p {self.project_root / dir_path}"
            )
            all_exist = all_exist and exists

        return all_exist

    def verify_core_files(self) -> bool:
        """Verify all required core files exist."""
        print("\n[FILES] Checking core files...")

        # Vault files (at project root - shared)
        vault_files = [
            ("vault/Dashboard.md", "Obsidian dashboard"),
            ("vault/Company_Handbook.md", "Company policies"),
            ("vault/Business_Goals.md", "Business objectives"),
        ]

        # Bronze tier files (at bronze root)
        bronze_files = [
            (".env.example", "Environment template"),
            (".gitignore", "Git ignore rules"),
            ("requirements.txt", "Python dependencies"),
            ("package.json", "Node.js dependencies"),
            ("README.md", "Bronze tier documentation"),
        ]

        # Shared files (at project root)
        shared_files = [
            (".specify/memory/constitution.md", "Project constitution"),
        ]

        all_exist = True

        # Check vault files at project root
        for file_path, description in vault_files:
            full_path = self.project_root / file_path
            exists = full_path.exists() and full_path.is_file()
            self.check(
                f"{description}: {file_path}",
                exists,
                f"File missing: {full_path}"
            )
            all_exist = all_exist and exists

        # Check bronze tier files
        for file_path, description in bronze_files:
            full_path = self.bronze_root / file_path
            exists = full_path.exists() and full_path.is_file()
            self.check(
                f"{description}: bronze/{file_path}",
                exists,
                f"File missing: {full_path}"
            )
            all_exist = all_exist and exists

        # Check shared files at project root
        for file_path, description in shared_files:
            full_path = self.project_root / file_path
            exists = full_path.exists() and full_path.is_file()
            self.check(
                f"{description}: {file_path}",
                exists,
                f"File missing: {full_path}"
            )
            all_exist = all_exist and exists

        return all_exist

    def verify_python_code(self) -> bool:
        """Verify Python code files exist and are valid."""
        print("\n[PYTHON] Checking Python code...")

        python_files = [
            ("src/watchers/base_watcher.py", "Base watcher class"),
            ("src/watchers/filesystem_watcher.py", "FileSystem watcher"),
            ("src/watchers/__init__.py", "Watchers package"),
            ("src/orchestrator.py", "Orchestrator"),
        ]

        all_valid = True
        for file_path, description in python_files:
            full_path = self.bronze_root / file_path
            exists = full_path.exists()

            if exists:
                # Try to compile the file
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        compile(f.read(), file_path, 'exec')
                    self.check(f"{description}: bronze/{file_path}", True)
                except SyntaxError as e:
                    self.check(
                        f"{description}: bronze/{file_path}",
                        False,
                        f"Syntax error: {e}"
                    )
                    all_valid = False
            else:
                self.check(f"{description}: bronze/{file_path}", False, "File missing")
                all_valid = False

        return all_valid

    def verify_environment(self) -> bool:
        """Verify environment configuration."""
        print("\n[ENVIRONMENT] Checking environment...")

        # Check if .env exists
        env_file = self.project_root / ".env"
        if env_file.exists():
            self.check(".env file exists", True)
            self.warn("Remember: .env should NEVER be committed to git!")
        else:
            self.warn(".env file not found (optional for Bronze tier)")
            print("   > Copy .env.example to .env and configure if needed")

        # Check Python version
        python_version = sys.version_info
        python_ok = python_version >= (3, 13)
        self.check(
            f"Python version: {python_version.major}.{python_version.minor}",
            python_ok,
            "Python 3.13+ required"
        )

        return python_ok

    def verify_dependencies(self) -> bool:
        """Verify Python dependencies can be imported."""
        print("\n[DEPENDENCIES] Checking Python dependencies...")

        # Core dependencies for Bronze tier
        dependencies = [
            ("pathlib", "Path handling (built-in)"),
            ("dotenv", "Environment variables"),
            ("watchdog", "File system monitoring"),
        ]

        all_available = True
        for module_name, description in dependencies:
            try:
                __import__(module_name)
                self.check(f"{description}: {module_name}", True)
            except ImportError:
                self.check(
                    f"{description}: {module_name}",
                    False,
                    f"Install with: pip install {module_name}"
                )
                all_available = False

        if not all_available:
            print("\n   [TIP] Install all dependencies with:")
            print("      pip install -r requirements.txt")

        return all_available

    def verify_git_setup(self) -> bool:
        """Verify git repository is properly configured."""
        print("\n[GIT] Checking git setup...")

        git_dir = self.project_root / ".git"
        is_git_repo = git_dir.exists() and git_dir.is_dir()
        self.check("Git repository initialized", is_git_repo)

        gitignore = self.project_root / ".gitignore"
        has_gitignore = gitignore.exists()
        self.check(".gitignore exists", has_gitignore)

        if has_gitignore:
            # Check if .env is in .gitignore
            with open(gitignore, 'r') as f:
                gitignore_content = f.read()
                has_env = '.env' in gitignore_content
                self.check(
                    ".env in .gitignore",
                    has_env,
                    "Add .env to .gitignore to prevent credential leaks!"
                )

        return is_git_repo and has_gitignore

    def run_all_checks(self) -> bool:
        """Run all verification checks."""
        print("="*60)
        print("Personal AI Employee - Setup Verification")
        print("="*60)

        self.verify_directory_structure()
        self.verify_core_files()
        self.verify_python_code()
        self.verify_environment()
        self.verify_dependencies()
        self.verify_git_setup()

        # Print summary
        print("\n" + "="*60)
        print("Verification Summary")
        print("="*60)
        print(f"[PASS] Checks passed: {self.checks_passed}")
        print(f"[FAIL] Checks failed: {self.checks_failed}")
        print(f"[WARN] Warnings: {len(self.warnings)}")

        if self.checks_failed == 0:
            print("\n[SUCCESS] Bronze tier setup is complete!")
            print("\nNext steps:")
            print("   1. Install dependencies: pip install -r requirements.txt")
            print("   2. Copy .env.example to .env (optional for Bronze)")
            print("   3. Test the watcher: python src/orchestrator.py")
            print("   4. Drop a file in dropzone/ to test")
            print("   5. Open vault/ in Obsidian")
            print("   6. Run Claude Code in vault/ directory")
            return True
        else:
            print("\n[WARN] Setup incomplete. Fix the issues above and run again.")
            return False


def main():
    """Main entry point."""
    verifier = SetupVerifier()
    success = verifier.run_all_checks()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
