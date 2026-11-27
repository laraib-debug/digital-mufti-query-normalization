# Technical Notes – Multilingual Query Preprocessor

## 1. Project Overview

The Multilingual Query Preprocessor is a standalone Python feature designed to standardize user queries before they enter an AI retrieval pipeline.

It supports English, Urdu and Roman Urdu text.

## 2. Dependencies

The feature uses Python's built-in modules:

- `re` – regular expressions for whitespace and punctuation cleanup.
- `unicodedata` – Unicode normalization.

No external Python packages are required for the normalizer itself.

## 3. Main Function

Function: `normalize_query(query)`

Input: A string containing a user query.

Output: A cleaned and normalized string.

### Processing stages

1. Validate that the input is a string.
2. Reject queries longer than 2,000 characters.
3. Apply Unicode NFC normalization.
4. Replace zero-width spaces with regular spaces.
5. Remove the Byte Order Mark (BOM).
6. Clean leading, trailing and repeated whitespace.
7. Convert text to lowercase.
8. Reduce repeated punctuation.

## 4. Error Handling

- Non-string input raises `TypeError`.
- Queries exceeding 2,000 characters raise `ValueError`.
- Empty and whitespace-only strings return an empty string.

## 5. Unicode Character Handling

NFC normalization standardizes canonically equivalent Unicode sequences.

The feature replaces the zero-width space (`U+200B`) and removes the Byte Order Mark (`U+FEFF`).

It preserves:

- Zero Width Joiner (`U+200D`)
- Zero Width Non-Joiner (`U+200C`)

These characters can affect Arabic-script character joining.

## 6. Testing

Automated testing uses Python's `unittest` framework.

The current test suite contains 17 test cases.

Latest recorded result:

- Passed: 17
- Failed: 0
- Execution time: 0.006 seconds

Manual testing also covered English, Urdu and Roman Urdu examples.

## 7. Performance

A repeated benchmark was performed:

- 300,000 calls per repetition.
- 9 repetitions.
- Median execution time used.

| Version | Median time |
|---|---:|
| Original | 5.565 microseconds |
| Updated | 7.813 microseconds |

The updated implementation has 40.40% relative time overhead, or approximately 2.248 additional microseconds per call.

This benchmark measures only the standalone normalizer.

## 8. Integration Status

The feature is currently a standalone implementation.

Integration with the official Digital Mufti application has not been performed or verified. Maintainer review and production deployment are pending.