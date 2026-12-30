# Python automation

The original repository was a learning scaffold. This review-branch addition demonstrates a concrete local automation task: checking CSV structure without modifying or printing its contents.

## CSV audit
The command uses Python's standard library only and does not need the historical scientific Python dependencies:

```bash
python csv_audit.py example.csv
```

It reports the column and data-row counts and flags blank/duplicate header names or rows with the wrong field count. Exit code 0 means no checked issue was found; 1 means a structure issue was found; 2 means the file could not be read or parsed. It does not validate field types, values, completeness or correctness.

The tool emits counts and issue categories, never cell values. Use only files you are allowed to inspect. It does not change the input, schedule work or send data outside the machine.

```bash
python -m unittest test_csv_audit.py
```

The package metadata uses this repository's name; the historical pinned requirements are preserved separately for notebook/ML experiments.
