"""
Config Utility: Configuration management utilities.

Provides configuration file management, validation, and conversion tools.
"""

from typing import Dict, Any

from clewcrew_common.file_ops import FileOperations


class ConfigUtility:
    """Configuration utility tools."""

    def __init__(self):
        self.file_ops = FileOperations()

    def load_config(self, file_path: str) -> Dict[str, Any]:
        """Load configuration from file.

        Args:
            file_path: Path to configuration file

        Returns:
            Configuration data
        """
        if file_path.endswith(".json"):
            return self.file_ops.read_json(file_path)
        elif file_path.endswith(".yaml") or file_path.endswith(".yml"):
            return self.file_ops.read_yaml(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_path}")

    def save_config(self, config: Dict[str, Any], file_path: str) -> str:
        """Save configuration to file.

        Args:
            config: Configuration data
            file_path: Output file path

        Returns:
            Saved file path
        """
        if file_path.endswith(".json"):
            self.file_ops.write_json(file_path, config)
        elif file_path.endswith(".yaml") or file_path.endswith(".yml"):
            self.file_ops.write_yaml(file_path, config)
        else:
            raise ValueError(f"Unsupported file type: {file_path}")

        return file_path

    def convert_config(self, input_path: str, output_path: str) -> str:
        """Convert configuration between formats.

        Args:
            input_path: Input configuration file
            output_path: Output configuration file

        Returns:
            Output file path
        """
        config = self.load_config(input_path)
        return self.save_config(config, output_path)

    def merge_configs(self, configs: list, output_path: str) -> str:
        """Merge multiple configuration files.

        Args:
            configs: List of configuration file paths
            output_path: Output configuration file

        Returns:
            Output file path
        """
        merged_config = {}

        for config_path in configs:
            config = self.load_config(config_path)
            merged_config.update(config)

        return self.save_config(merged_config, output_path)

    def validate_config(self, config: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """Validate configuration against schema.

        Args:
            config: Configuration to validate
            schema: Validation schema

        Returns:
            True if valid, False otherwise
        """
        # Basic validation - could be enhanced with jsonschema
        required_fields = schema.get("required", [])

        for field in required_fields:
            if field not in config:
                return False

        return True
