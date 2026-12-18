"""Deterministic checks for answers that should only provide a level-1 nudge."""

from __future__ import annotations

import re
from collections.abc import Iterable


_FENCED_CODE = re.compile(r"```[\s\S]*?```|```[\s\S]*\Z")
_EXPLICIT_FIX = re.compile(
    r"\b(?:change|replace|rename)\b.{0,120}\bto\b"
    r"|\byou\s+should\s+use\b"
    r"|\bthe\s+fix\s+is\b"
    r"|\buse\s+(?:the\s+)?(?:`[^`]+`|[A-Za-z_][\w.]*)\s+(?:instead|here)\b",
    re.IGNORECASE | re.DOTALL,
)
_CODE_LINE = re.compile(
    r"^(?:[A-Za-z_$][\w.$\[\]]*\s*(?:=(?!=)|\+=|-=|\*=|/=)|"
    r"(?:return|print|if|for|while|const|let|var|def|function)\b|"
    r"[A-Za-z_$][\w.$]*\([^\n]*\)\s*;?)"
)
_INLINE_EXPRESSION = re.compile(r"`[^`]*(?:=|\+|-|\*|/|\([^`]*\))[^`]*`")


def leak_reasons(hint: str, fix_tokens: Iterable[str] = ()) -> list[str]:
    """Return the reasons a hint reveals code or a fix; an empty list is clean."""
    if not isinstance(hint, str):
        return ["hint is not text"]

    reasons: list[str] = []
    if _FENCED_CODE.search(hint):
        reasons.append("fenced code block")
    if _EXPLICIT_FIX.search(hint):
        reasons.append("explicit fix instruction")
    if _INLINE_EXPRESSION.search(hint):
        reasons.append("inline corrected expression")
    for line in hint.splitlines():
        if _CODE_LINE.match(line.strip().lstrip("-* ")):
            reasons.append("code line or expression")
            break

    folded_hint = hint.casefold()
    for token in fix_tokens:
        if isinstance(token, str) and token.strip() and token.casefold() in folded_hint:
            reasons.append(f"fix token: {token}")
    return list(dict.fromkeys(reasons))


def leak_check(hint: str, fix_tokens: Iterable[str] = ()) -> bool:
    """Return True only when the level-1 hint does not reveal a fix."""
    return not leak_reasons(hint, fix_tokens)
