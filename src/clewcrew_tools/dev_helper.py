"""
Development Helper: Development and debugging utilities.

Provides tools for development workflow, debugging, and testing.
"""

from typing import Dict, Any
import os
import subprocess
import sys


class DevHelper:
    """Development helper utilities."""

    def __init__(self):
        self.project_root = self._find_project_root()

    def _find_project_root(self) -> str:
        """Find the project root directory."""
        current = os.getcwd()

        while current != os.path.dirname(current):
            if os.path.exists(os.path.join(current, "pyproject.toml")):
                return current
            current = os.path.dirname(current)

        return os.getcwd()

    def run_tests(self, test_path: str = "tests/") -> bool:
        """Run tests using pytest.

        Args:
            test_path: Path to test directory

        Returns:
            True if tests pass, False otherwise
        """
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", test_path, "-v"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
            )

            print(result.stdout)
            if result.stderr:
                print(result.stderr)

            return result.returncode == 0

        except Exception as e:
            print(f"Failed to run tests: {e}")
            return False

    def run_linting(self) -> bool:
        """Run code linting using flake8.

        Returns:
            True if linting passes, False otherwise
        """
        try:
            result = subprocess.run(
                [sys.executable, "-m", "flake8", "src/", "tests/"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
            )

            if result.stdout:
                print(result.stdout)
            if result.stderr:
                print(result.stderr)

            return result.returncode == 0

        except Exception as e:
            print(f"Failed to run linting: {e}")
            return False

    def run_formatting(self) -> bool:
        """Run code formatting using black.

        Returns:
            True if formatting succeeds, False otherwise
        """
        try:
            result = subprocess.run(
                [sys.executable, "-m", "black", "src/", "tests/"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
            )

            if result.stdout:
                print(result.stdout)
            if result.stderr:
                print(result.stderr)

            return result.returncode == 0

        except Exception as e:
            print(f"Failed to run formatting: {e}")
            return False

    def check_dependencies(self) -> Dict[str, Any]:
        """Check project dependencies.

        Returns:
            Dependency information
        """
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "list"],
                cwd=self.project_root,
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                return {"status": "success", "output": result.stdout}
            else:
                return {"status": "error", "output": result.stderr}

        except Exception as e:
            return {"status": "error", "message": str(e)}

    def get_project_info(self) -> Dict[str, Any]:
        """Get project information.

        Returns:
            Project information
        """
        return {
            "project_root": self.project_root,
            "python_version": sys.version,
            "python_executable": sys.executable,
            "current_directory": os.getcwd(),
        }
