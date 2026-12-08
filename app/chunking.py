import re
from typing import Literal

Strategy = Literal['fixed', 'sentence']

def chunk_text(text: str, strategy: Strategy, size: int = 180, overlap: int = 30) -> list[str]:
    if not 0 <= overlap < size:
        raise ValueError('Invalid overlap')
    words = text.split()
    if strategy == 'fixed':
        return [' '.join(words[i:i+size]) for i in range(0, len(words), size-overlap) if i == 0 or i+overlap < len(words)]
    chunks: list[str] = []
    current: list[str] = []
    for sentence in re.split(r'(?<=[.!?])\s+', text.strip()):
        parts = sentence.split()
        for i in range(0, len(parts), size):
            part = parts[i:i+size]
            if current and len(current)+len(part)>size:
                chunks.append(' '.join(current)); current = []
            current.extend(part)
    if current:
        chunks.append(' '.join(current))
    return chunks
