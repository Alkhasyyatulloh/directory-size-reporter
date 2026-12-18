# directory-size-reporter

Report total size, largest files, and size by extension for a directory.

## Features
- Recursive scan with human-readable sizes
- Top largest files list
- Totals grouped by file extension
- No external dependencies

## Usage

```bash
python3 directory_size_reporter.py ~/Downloads --top 10
python3 directory_size_reporter.py --help
```

## Tests

```bash
python3 -m unittest test_directory_size_reporter -v
```

## License

MIT
