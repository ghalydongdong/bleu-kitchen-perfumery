#!/usr/bin/env python3
"""Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe."""
from pathlib import Path

TEXT = "Makes 50 g. Top: lemon 1.5 g, grapefruit 1.5 g, mint 0.5 g. Heart: ginger 1 g. Base: cedarwood 1.5 g, sandalwood 1 g, incense 0.5 g. Oils total 7.5 g, plus 42.5 g perfumer's alcohol.\n1. Put base oils in a clean glass bottle; swirl 1 minute.\n2. Add ginger, then the top notes; swirl again.\n3. Pour in alcohol, cap tightly, shake 30 seconds.\n4. Macerate 14 days in a dark cupboard, shaking daily; harsh citrus softens, woods deepen.\n5. Patch test first: dab one drop on the inner elbow, wait 24 hours, and do not wear it if skin stings or reddens."


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
