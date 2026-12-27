def chunk_text(text, chunk_size=500, overlap=100):
    """
    Splits text into overlapping chunks.

    Args:
        text (str): Full extracted text from PDF.
        chunk_size (int): Maximum characters per chunk.
        overlap (int): Characters shared between consecutive chunks.

    Returns:
        list: List of text chunks.
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(text[start:end])

        start += chunk_size - overlap

    return chunks