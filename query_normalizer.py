
import re
import unicodedata


MAX_QUERY_LENGTH = 2000


def normalize_query(query):
    """
    Prepare a user query for the retrieval pipeline.

    Supports:
    - English, Urdu and Roman Urdu text
    - Unicode NFC normalization
    - Extra whitespace cleanup
    - Zero-width space and BOM handling
    - Repeated punctuation reduction
    - Input type and length validation

    Arabic-script joining characters (ZWJ and ZWNJ) are preserved.
    """

    if not isinstance(query, str):
        raise TypeError("Query must be a string.")

    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError(
            f"Query must not exceed {MAX_QUERY_LENGTH} characters."
        )

    # Apply Unicode canonical normalization
    query = unicodedata.normalize("NFC", query)

    # Replace zero-width spaces with normal spaces
    query = query.replace("\u200b", " ")

    # Remove byte order mark if present
    query = query.replace("\ufeff", "")

    # Clean leading, trailing and repeated whitespace
    query = query.strip()
    query = re.sub(r"\s+", " ", query)

    # Convert English text to lowercase
    query = query.lower()

    # Reduce repeated punctuation
    query = re.sub(r"([!?.,؟،])\1+", r"\1", query)

    return query


if __name__ == "__main__":
    test_queries = [
        "  WHAT IS FASTING?  ",
        "Roza   kya hai???",
        "  روزہ کیا ہے؟  ",
        "How   can I pray???",
        "Roza\u200bkya hai",
        "What is \ufeffIslam?"
    ]

    for question in test_queries:
        print("Original:", repr(question))
        print("Normalized:", repr(normalize_query(question)))
        print("-" * 40)
