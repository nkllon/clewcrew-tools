"""
CLI interface for clewcrew-tools.

Provides command-line access to utility tools.
"""

import click
import sys
from pathlib import Path

from .code_analyzer import CodeAnalyzer
from .report_generator import ReportGenerator
from .config_utility import ConfigUtility
from .dev_helper import DevHelper
from .integration_tool import IntegrationTool


@click.group()
@click.version_option(version="0.1.0")
def main():
    """clewcrew-tools: Utility tools for the clewcrew system."""
    pass


@main.command()
@click.argument("path", type=click.Path(exists=True))
@click.option("--output", "-o", help="Output file path")
@click.option(
    "--format",
    "-f",
    type=click.Choice(["json", "yaml", "md"]),
    default="json",
    help="Output format",
)
def analyze(path, output, format):
    """Analyze code in a file or directory."""
    analyzer = CodeAnalyzer()

    if Path(path).is_file():
        result = analyzer.analyze_file(path)
    else:
        result = analyzer.analyze_directory(path)

    if output:
        generator = ReportGenerator()
        if format == "json":
            generator.generate_json_report(result, output)
        elif format == "yaml":
            generator.generate_yaml_report(result, output)
        elif format == "md":
            generator.generate_markdown_report(result, output)
        click.echo(f"Report saved to {output}")
    else:
        click.echo_json(result)


@main.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.argument("output_file", type=click.Path())
def convert_config(input_file, output_file):
    """Convert configuration between formats."""
    utility = ConfigUtility()

    try:
        utility.convert_config(input_file, output_file)
        click.echo(f"Configuration converted to {output_file}")
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.argument("config_files", nargs=-1, type=click.Path(exists=True))
@click.argument("output_file", type=click.Path())
def merge_configs(config_files, output_file):
    """Merge multiple configuration files."""
    utility = ConfigUtility()

    try:
        utility.merge_configs(list(config_files), output_file)
        click.echo(f"Configurations merged to {output_file}")
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
def run_tests():
    """Run project tests."""
    helper = DevHelper()

    if helper.run_tests():
        click.echo("✅ Tests passed")
    else:
        click.echo("❌ Tests failed", err=True)
        sys.exit(1)


@main.command()
def lint():
    """Run code linting."""
    helper = DevHelper()

    if helper.run_linting():
        click.echo("✅ Linting passed")
    else:
        click.echo("❌ Linting failed", err=True)
        sys.exit(1)


@main.command()
def format_code():
    """Run code formatting."""
    helper = DevHelper()

    if helper.run_formatting():
        click.echo("✅ Code formatted")
    else:
        click.echo("❌ Formatting failed", err=True)
        sys.exit(1)


@main.command()
def project_info():
    """Show project information."""
    helper = DevHelper()
    info = helper.get_project_info()

    click.echo("Project Information:")
    for key, value in info.items():
        click.echo(f"  {key}: {value}")


@main.command()
@click.argument("name")
@click.option("--config", "-c", help="Configuration file path")
def register_integration(name, config):
    """Register an integration."""
    tool = IntegrationTool()

    if config:
        utility = ConfigUtility()
        config_data = utility.load_config(config)
        tool.register_integration(name, config_data)
        click.echo(f"Integration '{name}' registered from {config}")
    else:
        click.echo("Please provide a configuration file with --config")


@main.command()
@click.argument("name")
def validate_integration(name):
    """Validate an integration configuration."""
    tool = IntegrationTool()
    result = tool.validate_integration(name)

    if result["valid"]:
        click.echo(f"✅ Integration '{name}' is valid")
    else:
        click.echo(
            f"❌ Integration '{name}' validation failed: {result['error']}", err=True
        )
        sys.exit(1)


@main.command()
def list_integrations():
    """List all registered integrations."""
    tool = IntegrationTool()
    integrations = tool.list_integrations()

    if integrations:
        click.echo("Registered Integrations:")
        for name in integrations:
            click.echo(f"  - {name}")
    else:
        click.echo("No integrations registered")


if __name__ == "__main__":
    main()
