"""Context engineering: measure before you send, trim what is too big, keep within a budget."""
from .providers import count_tokens


def trim_tool_result(text: str, max_tokens: int) -> str:
    """Keep the start and the end of a large tool result (where the useful parts usually are)."""
    if count_tokens(text) <= max_tokens:
        return text
    keep = max_tokens * 4 // 2  # characters to keep at each end
    dropped = len(text) - 2 * keep
    return f"{text[:keep]}\n...[{dropped} characters trimmed]...\n{text[-keep:]}"


def build_prompt(question: str, documents: list[str], max_tokens: int) -> str:
    """Instructions first, then documents (most relevant first) while they fit, the question last."""
    header = "Answer using only the documents below.\n"
    footer = f"\nQuestion: {question}"
    used = count_tokens(header + footer)
    parts = [header]
    for i, doc in enumerate(documents, start=1):
        block = f"\n[doc {i}] {doc}"
        if used + count_tokens(block) > max_tokens:
            parts.append(f"\n[{len(documents) - i + 1} less relevant documents left out]")
            break
        parts.append(block)
        used += count_tokens(block)
    return "".join(parts) + footer
