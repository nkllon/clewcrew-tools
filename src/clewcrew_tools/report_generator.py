"""
Report Generator: Generate various types of reports.

Provides report generation for analysis results, metrics, and summaries.
"""

from typing import Dict, Any
from datetime import datetime

from clewcrew_common.file_ops import FileOperations


class ReportGenerator:
    """Generate various types of reports."""

    def __init__(self):
        self.file_ops = FileOperations()

    def generate_json_report(self, data: Dict[str, Any], output_path: str) -> str:
        """Generate JSON report.

        Args:
            data: Data to include in report
            output_path: Output file path

        Returns:
            Generated file path
        """
        report_data = {"generated_at": datetime.now().isoformat(), "data": data}

        self.file_ops.write_json(output_path, report_data)
        return output_path

    def generate_yaml_report(self, data: Dict[str, Any], output_path: str) -> str:
        """Generate YAML report.

        Args:
            data: Data to include in report
            output_path: Output file path

        Returns:
            Generated file path
        """
        report_data = {"generated_at": datetime.now().isoformat(), "data": data}

        self.file_ops.write_yaml(output_path, report_data)
        return output_path

    def generate_markdown_report(self, data: Dict[str, Any], output_path: str) -> str:
        """Generate Markdown report.

        Args:
            data: Data to include in report
            output_path: Output file path

        Returns:
            Generated file path
        """
        markdown_content = self._data_to_markdown(data)

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        return output_path

    def _data_to_markdown(self, data: Dict[str, Any]) -> str:
        """Convert data to Markdown format."""
        lines = ["# Analysis Report", ""]

        if "generated_at" in data:
            lines.append(f"**Generated:** {data['generated_at']}")
            lines.append("")

        if "directory" in data:
            lines.append(f"**Directory:** {data['directory']}")
            lines.append("")

        if "summary" in data:
            lines.append("## Summary")
            summary = data["summary"]
            for key, value in summary.items():
                lines.append(f"- **{key.replace('_', ' ').title()}:** {value}")
            lines.append("")

        if "files" in data:
            lines.append("## File Analysis")
            for file_data in data["files"]:
                if "error" in file_data:
                    lines.append(f"### {file_data['file']}")
                    lines.append(f"**Error:** {file_data['error']}")
                    lines.append("")
                else:
                    lines.append(f"### {file_data['file']}")
                    metrics = file_data.get("metrics", {})
                    for metric, value in metrics.items():
                        lines.append(
                            f"- **{metric.replace('_', ' ').title()}:** {value}"
                        )
                    lines.append("")

        return "\n".join(lines)
