# clewcrew-tools 🧠✨

**Utility tools for the clewcrew hallucination detection system**

The clewcrew-tools package provides a comprehensive set of command-line utilities and tools for development, analysis, and integration. It includes code analysis, report generation, configuration management, and development workflow tools.

## 🚀 Features

- **Code Analyzer**: Static code analysis with metrics and issue detection
- **Report Generator**: Generate reports in JSON, YAML, and Markdown formats
- **Config Utility**: Configuration file management and conversion tools
- **Dev Helper**: Development workflow and testing utilities
- **Integration Tool**: Integration configuration management

## 📦 Installation

```bash
# Install from PyPI
pip install clewcrew-tools

# Or install from source
git clone https://github.com/clewcrew/clewcrew-tools.git
cd clewcrew-tools
pip install -e .
```

## 🎯 Quick Start

### Code Analysis

```bash
# Analyze a single file
clewcrew-tools analyze src/my_module.py

# Analyze a directory
clewcrew-tools analyze src/

# Generate report in different formats
clewcrew-tools analyze src/ --output report.json --format json
clewcrew-tools analyze src/ --output report.yaml --format yaml
clewcrew-tools analyze src/ --output report.md --format md
```

### Configuration Management

```bash
# Convert configuration between formats
clewcrew-tools convert-config config.yaml config.json

# Merge multiple configuration files
clewcrew-tools merge-configs config1.yaml config2.yaml merged.yaml
```

### Development Workflow

```bash
# Run tests
clewcrew-tools run-tests

# Run linting
clewcrew-tools lint

# Format code
clewcrew-tools format-code

# Show project information
clewcrew-tools project-info
```

### Integration Management

```bash
# Register integration from config file
clewcrew-tools register-integration my-service --config service.yaml

# Validate integration configuration
clewcrew-tools validate-integration my-service

# List all integrations
clewcrew-tools list-integrations
```

## 🛠️ CLI Commands

### analyze
Analyze code in a file or directory.

```bash
clewcrew-tools analyze <path> [--output <file>] [--format <format>]
```

**Options:**
- `--output, -o`: Output file path for reports
- `--format, -f`: Output format (json, yaml, md)

### convert-config
Convert configuration between formats.

```bash
clewcrew-tools convert-config <input_file> <output_file>
```

### merge-configs
Merge multiple configuration files.

```bash
clewcrew-tools merge-configs <config_files...> <output_file>
```

### run-tests
Run project tests using pytest.

```bash
clewcrew-tools run-tests
```

### lint
Run code linting using flake8.

```bash
clewcrew-tools lint
```

### format-code
Run code formatting using black.

```bash
clewcrew-tools format-code
```

### project-info
Show project information.

```bash
clewcrew-tools project-info
```

### register-integration
Register an integration configuration.

```bash
clewcrew-tools register-integration <name> [--config <file>]
```

**Options:**
- `--config, -c`: Configuration file path

### validate-integration
Validate an integration configuration.

```bash
clewcrew-tools validate-integration <name>
```

### list-integrations
List all registered integrations.

```bash
clewcrew-tools list-integrations
```

## 🏗️ Architecture

```
clewcrew-tools/
├── CodeAnalyzer          # Static code analysis
├── ReportGenerator       # Report generation
├── ConfigUtility         # Configuration management
├── DevHelper            # Development utilities
└── IntegrationTool      # Integration management
```

## 📚 API Reference

### CodeAnalyzer

- `analyze_file(file_path)`: Analyze a single Python file
- `analyze_directory(directory)`: Analyze all Python files in a directory

### ReportGenerator

- `generate_json_report(data, output_path)`: Generate JSON report
- `generate_yaml_report(data, output_path)`: Generate YAML report
- `generate_markdown_report(data, output_path)`: Generate Markdown report

### ConfigUtility

- `load_config(file_path)`: Load configuration from file
- `save_config(config, file_path)`: Save configuration to file
- `convert_config(input_path, output_path)`: Convert between formats
- `merge_configs(configs, output_path)`: Merge multiple configs

### DevHelper

- `run_tests(test_path)`: Run project tests
- `run_linting()`: Run code linting
- `run_formatting()`: Run code formatting
- `check_dependencies()`: Check project dependencies
- `get_project_info()`: Get project information

### IntegrationTool

- `register_integration(name, config)`: Register integration
- `get_integration(name)`: Get integration configuration
- `list_integrations()`: List all integrations
- `validate_integration(name)`: Validate integration
- `export_integration_config(name, format)`: Export configuration

## 🔌 Custom Tools

Create custom tools by extending the base classes:

```python
from clewcrew_tools import CodeAnalyzer

class CustomAnalyzer(CodeAnalyzer):
    def analyze_file(self, file_path):
        # Custom analysis logic
        result = super().analyze_file(file_path)
        # Add custom metrics
        result["custom_metric"] = self._calculate_custom_metric(file_path)
        return result
    
    def _calculate_custom_metric(self, file_path):
        # Your custom logic here
        return 42
```

## 🧪 Testing

```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=clewcrew_tools tests/

# Run specific test
pytest tests/test_code_analyzer.py::test_analyze_file
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔗 Related Projects

- [clewcrew-common](https://github.com/clewcrew/clewcrew-common): Common utilities and data models
- [clewcrew-framework](https://github.com/clewcrew/clewcrew-framework): Core framework components
- [clewcrew-core](https://github.com/clewcrew/clewcrew-core): Core orchestration engine
- [clewcrew-validators](https://github.com/clewcrew/clewcrew-validators): Validation components

---

**Ready to streamline your development workflow with clewcrew-tools!** 🚀✨
