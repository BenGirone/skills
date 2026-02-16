---
name: csv-processing
description: Process and modify CSV files efficiently. Loads only schema information to minimize context usage, then writes and executes Python code to perform operations. Defaults to in-place editing and auto-cleans scripts unless explicitly asked to save them. Use when working with CSV files, data transformations, filtering, or analysis.
---

# CSV Processing Skill

This skill efficiently processes CSV files by loading only schema information, then writing and executing Python code to perform operations. It minimizes token usage while providing powerful data manipulation capabilities.

## Core Principles

1. **Schema-first approach**: Only load enough data to understand the CSV structure (column names, data types, sample rows)
2. **Code execution**: Write Python scripts to perform operations rather than loading entire files into context
3. **In-place editing by default**: Modify files directly unless user specifies otherwise
4. **Auto-cleanup**: Delete temporary scripts after execution unless explicitly asked to keep them
5. **Template reuse**: Use the boilerplate template to reduce token usage

## Workflow

### Step 1: Schema Discovery

When a CSV file is provided, first examine only the structure:

```bash
# Read just the header and a few sample rows
head -n 5 filename.csv
```

Or use Python to get schema information:

```python
import pandas as pd
df = pd.read_csv('filename.csv', nrows=5)
print(df.dtypes)
print(df.columns.tolist())
print(df.head())
```

**Never load the entire CSV into context** unless the file is very small (< 20 rows). For larger files, work with the schema and write code.

### Step 2: Operation Planning

Based on the schema and user request, plan the operation:
- What columns are involved?
- What transformation is needed?
- Does it require in-place editing or a new file?
- Are there any data type considerations?

### Step 3: Script Generation

Use the boilerplate template from `templates/csv_processor_template.py` as a starting point. This reduces token usage by avoiding repetitive code generation.

**Key behaviors:**
- **Default**: In-place editing (modify the original file)
- **User says "save as" or "create new"**: Create a new file
- **User says "make a script"**: Create script but delete after execution (unless they say "and save it")
- **User says "make a script... and save it"**: Create script and keep it

### Step 4: Script Execution

Execute the generated script:

```bash
python temp_csv_processor.py
```

### Step 5: Cleanup

**Default behavior**: Delete the script after successful execution.

**Keep script if**:
- User explicitly says "save it", "keep it", "don't delete it", or similar
- User says "make a script... and save it" (note the "and save it" part)

**Delete script if**:
- User says "make a script to do..." (without "and save it")
- Normal operation completes successfully
- User doesn't mention keeping the script

## Script Naming Convention

- Temporary scripts: `temp_csv_processor.py` (or `temp_csv_processor_<timestamp>.py` if multiple operations)
- Scripts to keep: `csv_processor.py` or user-specified name

## Common Operations

### Filtering Rows
```python
df = df[df['column'] > value]
```

### Adding Columns
```python
df['new_column'] = df['column1'] + df['column2']
```

### Modifying Columns
```python
df['column'] = df['column'].apply(lambda x: transformation(x))
```

### Removing Columns
```python
df = df.drop(columns=['column1', 'column2'])
```

### Sorting
```python
df = df.sort_values(by='column', ascending=False)
```

### Aggregations
```python
result = df.groupby('column').agg({'other_column': 'sum'})
```

## Error Handling

Always include error handling in scripts:
- Check if file exists
- Validate column names exist
- Handle data type mismatches
- Provide clear error messages

## Example Workflow

**User**: "Remove rows where status is 'inactive' from data.csv"

1. Load schema: `head -n 5 data.csv` or `pd.read_csv('data.csv', nrows=5)`
2. Confirm 'status' column exists
3. Write script using template:
   ```python
   import pandas as pd
   df = pd.read_csv('data.csv')
   df = df[df['status'] != 'inactive']
   df.to_csv('data.csv', index=False)
   ```
4. Execute: `python temp_csv_processor.py`
5. Delete script (default behavior)
6. Confirm completion

**User**: "Make a script to add a calculated column and save it"

1. Load schema
2. Write script with calculation
3. Execute script
4. **Keep the script** (user said "and save it")

## Best Practices

- Always use `index=False` when saving CSV files unless index is meaningful
- Handle encoding issues (specify `encoding='utf-8'` if needed)
- Preserve data types when possible
- Use `pd.read_csv()` with appropriate parameters (dtype, parse_dates, etc.)
- For very large files, consider chunking or streaming approaches
- Validate results after operations (show summary statistics if helpful)

## Template Usage

Reference `templates/csv_processor_template.py` when generating scripts. Copy the structure and modify as needed rather than writing from scratch each time.
