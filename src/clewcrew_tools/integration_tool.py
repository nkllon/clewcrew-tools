"""
Integration Tool: Integration and deployment utilities.

Provides tools for integrating with external systems and deployment.
"""

from typing import Dict, Any, List
import json
import yaml


class IntegrationTool:
    """Integration and deployment utilities."""

    def __init__(self):
        self.integrations = {}

    def register_integration(self, name: str, config: Dict[str, Any]) -> None:
        """Register an integration configuration.

        Args:
            name: Integration name
            config: Integration configuration
        """
        self.integrations[name] = config

    def get_integration(self, name: str) -> Dict[str, Any]:
        """Get integration configuration.

        Args:
            name: Integration name

        Returns:
            Integration configuration
        """
        return self.integrations.get(name, {})

    def list_integrations(self) -> List[str]:
        """List all registered integrations.

        Returns:
            List of integration names
        """
        return list(self.integrations.keys())

    def validate_integration(self, name: str) -> Dict[str, Any]:
        """Validate an integration configuration.

        Args:
            name: Integration name

        Returns:
            Validation result
        """
        if name not in self.integrations:
            return {"valid": False, "error": "Integration not found"}

        config = self.integrations[name]
        required_fields = config.get("required_fields", [])

        missing_fields = []
        for field in required_fields:
            if field not in config:
                missing_fields.append(field)

        if missing_fields:
            return {
                "valid": False,
                "error": f"Missing required fields: {missing_fields}",
            }

        return {"valid": True, "config": config}

    def export_integration_config(self, name: str, format: str = "json") -> str:
        """Export integration configuration.

        Args:
            name: Integration name
            format: Export format (json or yaml)

        Returns:
            Configuration as string
        """
        if name not in self.integrations:
            raise ValueError(f"Integration '{name}' not found")

        config = self.integrations[name]

        if format.lower() == "json":
            return json.dumps(config, indent=2)
        elif format.lower() == "yaml":
            return yaml.dump(config, default_flow_style=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

    def import_integration_config(
        self, name: str, config_str: str, format: str = "json"
    ) -> None:
        """Import integration configuration.

        Args:
            name: Integration name
            config_str: Configuration string
            format: Import format (json or yaml)
        """
        if format.lower() == "json":
            config = json.loads(config_str)
        elif format.lower() == "yaml":
            config = yaml.safe_load(config_str)
        else:
            raise ValueError(f"Unsupported format: {format}")

        self.register_integration(name, config)
