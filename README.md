# Multilingual Query Preprocessor

A Python-based query preprocessing feature for English, Urdu and Roman Urdu text.

## Features

- Unicode NFC normalization.
- Extra whitespace cleanup.
- Zero-width space handling.
- Byte Order Mark removal.
- English lowercase conversion.
- Repeated punctuation reduction.
- Input type validation.
- Maximum query length of 2,000 characters.
- Preservation of Arabic-script joining characters.

## Project Files

| File | Description |
|---|---|
| `query_normalizer.py` | Main implementation |
| `query_normalizer_v1_backup.py` | Backup of the earlier implementation |
| `test_query_normalizer.py` | Automated unit tests |
| `benchmark_speed.py` | Original-versus-updated speed benchmark |
| `FEATURE_REPORT.md` | Feature evaluation report |
| `TECHNICAL_NOTES.md` | Technical documentation |

## Requirements

- Python 3.10 or later.
- No external packages required for the normalizer.

## How to Run

Run the demonstration:

```bash
python query_normalizer.py
```

Run automated tests:

```bash
python -m unittest -v
```

Run the benchmark:

```bash
python benchmark_speed.py
```

## Example

Input:

```text
"  WHAT IS FASTING???  "
```

Output:

```text
"what is fasting?"
```

## Latest Test Results

- Total tests: 17
- Passed: 17
- Failed: 0

## Project Status

This is a standalone feature candidate developed for the Digital Mufti internship task.

Official application integration, maintainer code review and production deployment are pending.