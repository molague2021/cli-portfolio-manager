# CLI Portfolio Manager

A command-line tool that automatically scans your local repositories and generates a portfolio summary by analyzing README files for technology mentions.

## Features

- **Automatic Discovery**: Scans the parent directory for project folders
- **Technology Extraction**: Identifies technologies mentioned in README files
- **Clean Output**: Displays a formatted table of projects and their associated technologies
- **Configurable Tech Stack**: Easily customizable list of technologies to detect

## Technologies Detected

- React
- Python
- JavaScript
- SQL
- Go
- CSS

## Installation

1. Clone or download this repository
2. Ensure Python 3.x is installed on your system
3. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

## Usage

1. Place this tool in a directory alongside your project repositories
2. Run the script:
   ```bash
   python main.py
   ```

The tool will scan the parent directory (`../`) for folders, read any README files, and display a summary table.

## Example Output

```
Portfolio Projects Summary     | Technologies Used
----------------------------------------
project1                       | React, JavaScript
project2                       | Python, SQL
my-go-app                      | Go
```

## Requirements

- Python 3.x
- Access to parent directory containing project repositories

## Customization

To add more technologies to detect, modify the `technologies` list in `main.py`:

```python
technologies = ["React", "Python", "JavaScript", "SQL", "Go", "CSS", "Node.js", "Django"]
```

## License

This project is open source. Feel free to use and modify as needed.