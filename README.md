# Async File Sorter

Sorts files from a source folder into an output folder by extension. Runs asynchronously using `asyncio` and `TaskGroup`.

No external dependencies — standard library only.

## Usage

```bash
python main.py <source_folder> <output_folder>
```

### Example

```bash
python main.py ./downloads ./sorted
```

This copies every file from `./downloads` (including subdirectories) into `./sorted/<extension>/`:

```
sorted/
├── txt/
│   └── notes.txt
├── py/
│   └── script.py
├── jpg/
│   └── photo.jpg
└── no_extension/
    └── Makefile
```

Files without an extension go into `no_extension/`. The last part of a compound extension is used (`.tar.gz` → `gz/`).

Original files are **copied**, not moved.

## Requirements

- Python 3.11+ (for `TaskGroup`)

## Author

Nazar Kovalchuk
