"""Summarize a browser selection against a question."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 3}

def summarize(selection: str, question: str) -> str:
    query = words(question)
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", selection.strip()) if part.strip()]
    if not query or not sentences:
        raise ValueError("selection and question required")
    kept = [sentence for sentence in sentences if words(sentence) & query]
    if not kept:
        raise LookupError("selection does not answer that")
    return " ".join(kept)

def main() -> None:
    print(summarize("Refunds take five days. Shipping is free.", "How long are refunds?"))

if __name__ == "__main__":
    main()
