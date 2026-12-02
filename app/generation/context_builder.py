from dataclasses import replace

HEADER_TOKENS = 20          # rough cost of the "[1] (source: ..., page N)" label

# 1. assuming 1 token = 4 char
def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)       
# 2. truncating the text if it exceed the token budget
def truncate_to_tokens(text: str, max_tokens: int) -> str:
    return text[: max(0, max_tokens) * 4].rsplit(" ", 1)[0]   # cut at a word boundary
#3. removing redundent text
def dedupe(chunks):
    """Drop chunks whose text is the same as, or inside, one we already kept."""
    kept, seen = [], []
    for c in chunks:
        norm = " ".join(c.text.split()).lower()
        if any(norm in s for s in seen):
            continue
        seen.append(norm)
        kept.append(c)
    return kept
#4.Take chunks best-first  
def select(chunks, max_tokens: int):
    """Take chunks best-first until the token budget is used up."""
    chosen, used = [], 0
    for c in chunks:
        cost = estimate_tokens(c.text) + HEADER_TOKENS
        if used + cost > max_tokens:
            if chosen:
                break                                   # something fits already, stop here
            c = replace(c, text=truncate_to_tokens(c.text, max_tokens - HEADER_TOKENS))
            cost = max_tokens                           # a long oversized chunk is trimmed, not dropped
        chosen.append(c)
        used += cost
    return chosen

def format_context(chunks) -> str:
    return "\n\n".join(
        f"[{i}] (source: {c.source}, page {c.page})\n{c.text}"
        for i, c in enumerate(chunks, 1)
    )

def build_context(chunks, max_tokens: int = 1500, reading_order: bool = False):
    """Return (context_text, chunks_actually_included). Cite against the second value."""
    if max_tokens < 50:
        raise ValueError("max_tokens is too small to hold even one passage")
    if not chunks:
        return "", []

    chosen = select(dedupe(chunks), max_tokens)
    if reading_order:
        chosen = sorted(chosen, key=lambda c: (c.source, c.page, c.chunk_index))
    return format_context(chosen), chosen