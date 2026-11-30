import re

# Lone UTF-16 surrogates (U+D800–U+DFFF) are not valid Unicode scalar values and cannot be
# UTF-8 encoded; pypdf emits them for PDFs with broken font CMaps (e.g. '\udc92' for a cp1252 ’).
_SURROGATES_RE = re.compile(r"[\ud800-\udfff]")


def strip_surrogates(text: str) -> str:
    """Remove lone surrogate code points so the text can be UTF-8 encoded (LLM SDKs, JSON, DB)."""
    if not text:
        return text
    return _SURROGATES_RE.sub("", text)
