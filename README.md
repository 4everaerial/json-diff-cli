# JSON Diff CLI

A fast, flexible command-line tool for comparing JSON files and data structures. Built for developers who need to quickly identify differences between JSON configurations, API responses, or data exports.

## Features

- 🔍 **Multiple Output Formats**: Unified diff, summary, and structured views
- 🚀 **Fast Processing**: Optimized for large JSON files
- 🎯 **Flexible Comparison**: Ignore array ordering, whitespace, or custom rules
- 📁 **File & Stdin Support**: Compare files or pipe JSON directly from commands
- 🎨 **Rich Output**: Colorized and formatted output for better readability
- ⚡ **Performance Focused**: Minimal memory footprint for large files

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd json-diff-cli

# Install in development mode
pip install -e .

# Or install globally
pip install .
```

## Quick Start

```bash
# Basic file comparison
json-diff file1.json file2.json

# Unified diff format
json-diff --format unified file1.json file2.json

# Summary view with key differences
json-diff --format summary config1.json config2.json

# Ignore array ordering
json-diff --ignore-order api_response_old.json api_response_new.json

# Use stdin for one file
cat data.json | json-diff - file2.json

# Save results to file
json-diff --output diff_report.json file1.json file2.json
```

## Usage

### Command Line Options

```bash
json-diff [OPTIONS] FILE1 FILE2

Arguments:
  FILE1  First JSON file or "-" for stdin
  FILE2  Second JSON file

Options:
  --format {unified,summary,structured}  Output format [default: unified]
  --context INTEGER                      Number of context lines for unified diff [default: 3]
  --ignore-order                         Ignore array ordering differences
  --ignore-whitespace                    Ignore whitespace differences
  --output, -o FILE                      Output file (default: stdout)
  --quiet, -q                            Suppress output, return exit code only
  --version                              Show version and exit
  --help                                 Show this message and exit
```

### Output Formats

#### 1. Unified Diff
Traditional diff format showing line-by-line differences:

```bash
json-diff --format unified old.json new.json
```

#### 2. Summary View
High-level overview of differences:

```bash
json-diff --format summary config1.json config2.json
```

#### 3. Structured View
Hierarchical JSON representation of differences:

```bash
json-diff --format structured data1.json data2.json
```

### Exit Codes

- `0`: JSON files are identical
- `1`: Error occurred (invalid JSON, file not found, etc.)
- `2`: JSON files are different

## Examples

### API Response Comparison
```bash
# Compare API responses before and after changes
curl -s https://api.example.com/users | json-diff - response_new.json

# Compare with array ordering ignored
json-diff --ignore-order api_v1.json api_v2.json
```

### Configuration File Comparison
```bash
# Compare production and development configs
json-diff --format summary prod_config.json dev_config.json

# Generate unified diff for review
json-diff --context 5 --format unified config_old.json config_new.json
```

### Data Pipeline Validation
```bash
# Validate data transformation
python transform_data.py input.json | json-diff - expected_output.json

# Check if exported data matches expected format
json-diff --quiet exported_data.json schema_reference.json
```

## Advanced Features

### Custom Diff Rules
Create custom comparison logic by extending the `JSONDiff` class:

```python
from json_diff_cli import JSONDiff

class CustomJSONDiff(JSONDiff):
    def __init__(self):
        super().__init__()
        # Add custom logic here
```

### Integration with CI/CD
```bash
# In CI pipelines to validate changes
if ! json-diff --quiet expected.json actual.json; then
    echo "Validation failed!"
    exit 1
fi
```

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Contributing
1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

### Building from Source
```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Install in development mode
pip install -e .
```

## Performance

- **Large File Support**: Efficiently handles JSON files up to 100MB+
- **Memory Optimized**: Processes files in chunks when needed
- **Fast Comparison**: Uses optimized algorithms for key difference detection

## Roadmap

- [ ] Colorized output support
- [ ] Live file monitoring for continuous diffing
- [ ] Plugin system for custom diff rules
- [ ] Integration with version control systems
- [ ] Web-based diff viewer

## License

MIT License - see LICENSE file for details.

## Support

- Issues: [GitHub Issues](https://github.com/username/json-diff-cli/issues)
- Documentation: [Wiki](https://github.com/username/json-diff-cli/wiki)
- Discussions: [GitHub Discussions](https://github.com/username/json-diff-cli/discussions)

---

Built with ❤️ for developers by developers.