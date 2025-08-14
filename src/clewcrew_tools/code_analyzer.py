"""
Code Analyzer: Static code analysis tools.

Provides code quality analysis, complexity metrics, and issue detection.
"""

from typing import Dict, Any, List
from pathlib import Path
import ast
import logging

from clewcrew_common.file_ops import FileOperations


class CodeAnalyzer:
    """Static code analysis tool."""

    def __init__(self):
        self.file_ops = FileOperations()
        self.logger = logging.getLogger(__name__)

    def analyze_file(self, file_path: str) -> Dict[str, Any]:
        """Analyze a single Python file.

        Args:
            file_path: Path to Python file

        Returns:
            Analysis results
        """
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

            tree = ast.parse(content)
            return self._analyze_ast(tree, file_path)

        except Exception as e:
            self.logger.error(f"Failed to analyze {file_path}: {e}")
            return {"error": str(e), "file": file_path}

    def _analyze_ast(self, tree: ast.AST, file_path: str) -> Dict[str, Any]:
        """Analyze AST for code metrics."""
        analyzer = ASTAnalyzer()
        analyzer.visit(tree)

        return {
            "file": file_path,
            "metrics": analyzer.get_metrics(),
            "issues": analyzer.get_issues(),
        }

    def analyze_directory(self, directory: str) -> Dict[str, Any]:
        """Analyze all Python files in a directory.

        Args:
            directory: Directory path

        Returns:
            Directory analysis results
        """
        results = {"directory": directory, "files": [], "summary": {}}

        try:
            py_files = list(Path(directory).rglob("*.py"))

            for py_file in py_files:
                if "test" not in py_file.name.lower():
                    file_result = self.analyze_file(str(py_file))
                    results["files"].append(file_result)

            results["summary"] = self._generate_summary(results["files"])

        except Exception as e:
            self.logger.error(f"Failed to analyze directory {directory}: {e}")
            results["error"] = str(e)

        return results

    def _generate_summary(self, file_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics from file results."""
        total_files = len(file_results)
        total_lines = sum(r.get("metrics", {}).get("lines", 0) for r in file_results)
        total_functions = sum(
            r.get("metrics", {}).get("functions", 0) for r in file_results
        )
        total_classes = sum(
            r.get("metrics", {}).get("classes", 0) for r in file_results
        )

        return {
            "total_files": total_files,
            "total_lines": total_lines,
            "total_functions": total_functions,
            "total_classes": total_classes,
            "average_complexity": total_functions / max(total_files, 1),
        }


class ASTAnalyzer(ast.NodeVisitor):
    """AST visitor for code analysis."""

    def __init__(self):
        self.metrics = {
            "lines": 0,
            "functions": 0,
            "classes": 0,
            "imports": 0,
            "variables": 0,
        }
        self.issues = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        """Visit function definitions."""
        self.metrics["functions"] += 1
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """Visit class definitions."""
        self.metrics["classes"] += 1
        self.generic_visit(node)

    def visit_Import(self, node: ast.Import) -> None:
        """Visit import statements."""
        self.metrics["imports"] += 1
        self.generic_visit(node)

    def visit_ImportFrom(self, node: ast.ImportFrom) -> None:
        """Visit from-import statements."""
        self.metrics["imports"] += 1
        self.generic_visit(node)

    def visit_Assign(self, node: ast.Assign) -> None:
        """Visit assignment statements."""
        self.metrics["variables"] += 1
        self.generic_visit(node)

    def get_metrics(self) -> Dict[str, Any]:
        """Get collected metrics."""
        return self.metrics.copy()

    def get_issues(self) -> List[Dict[str, Any]]:
        """Get detected issues."""
        return self.issues.copy()
