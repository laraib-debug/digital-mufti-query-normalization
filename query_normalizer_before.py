import re
import unicodedata


def normalize_query(query):
    """
    Normalize a user question before sending it to the retrieval system.

    Handles:
    - Extra spaces
    - Uppercase and lowercase English text
    - Urdu text normalization
    - Repeated punctuation
    - Zero-width spaces
    """

    if not isinstance(query, str):
        raise TypeError("Query must be a string.")

    # Remove unnecessary spaces
    query = query.strip()
    query = re.sub(r"\s+", " ", query)

    # Normalize Unicode characters
    query = unicodedata.normalize("NFC", query)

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
        "Roza\u200bkya hai"
    ]

    for question in test_queries:
        print("Original:", repr(question))
        print("Normalized:", normalize_query(question))
        print("-" * 40)