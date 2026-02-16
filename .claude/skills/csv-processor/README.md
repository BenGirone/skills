# CSV Processing Agent Skill

An Agent Skill for efficiently processing and modifying CSV files with minimal token usage.

## Features

- **Schema-first approach**: Only loads column names and sample data, not entire files
- **Python code execution**: Writes and executes Python scripts for data operations
- **In-place editing by default**: Modifies files directly unless specified otherwise
- **Auto-cleanup**: Deletes temporary scripts after execution (unless asked to keep them)
- **Template reuse**: Uses boilerplate template to reduce token consumption

## Structure

```
csv-skill/
├── SKILL.md                          # Main skill instructions
├── templates/
│   └── csv_processor_template.py    # Boilerplate Python script template
└── README.md                         # This file
```

## Usage

This skill is automatically triggered when working with CSV files. Simply mention CSV operations in your conversation with Claude, and the skill will:

1. Examine the CSV schema (header + sample rows)
2. Generate appropriate Python code using the template
3. Execute the code to perform the operation
4. Clean up temporary scripts (unless you ask to keep them)

### Examples

**In-place editing (default):**
- "Remove rows where status is 'inactive' from data.csv"
- "Add a column that calculates the sum of columns A and B"
- "Sort data.csv by the 'date' column"

**Create new file:**
- "Create a new file with only active users"
- "Save the filtered data as filtered_data.csv"

**Keep script:**
- "Make a script to process the CSV and save it"
- "Create a script to do this transformation and keep it"

**Temporary script (default):**
- "Make a script to do this" (script will be deleted after execution)

## Installation

### Claude Code
Place this skill directory in `.claude/skills/` or your project's `.claude/skills/` directory.

### Claude API
Upload as a zip file via the Skills API (`/v1/skills` endpoints).

### Claude.ai
Upload as a zip file through Settings > Features.

## Requirements

- Python 3.x
- pandas library (pre-installed in Claude's execution environment)

## Notes

- The skill prioritizes efficiency by loading minimal context
- Scripts are automatically cleaned up to keep the workspace tidy
- The template reduces token usage by providing reusable boilerplate code
