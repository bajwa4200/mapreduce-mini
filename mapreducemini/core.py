import re
from collections import defaultdict
from pathlib import Path
from typing import Callable, Iterable

WORD_RE = re.compile(r"[A-Za-z0-9_]+")

def map_words(text: str) -> list[tuple[str, int]]:
    return [(w.lower(), 1) for w in WORD_RE.findall(text)]

def shuffle(pairs: Iterable[tuple[str, int]]) -> dict[str, list[int]]:
    out: dict[str, list[int]] = defaultdict(list)
    for k, v in pairs:
        out[k].append(v)
    return out

def reduce_counts(groups: dict[str, list[int]]) -> dict[str, int]:
    return {k: sum(vs) for k, vs in groups.items()}

def word_count(texts: Iterable[str]) -> dict[str, int]:
    mapped = []
    for t in texts:
        mapped.extend(map_words(t))
    return reduce_counts(shuffle(mapped))

def word_count_files(paths: Iterable[Path]) -> dict[str, int]:
    return word_count(p.read_text(encoding="utf-8") for p in paths)
