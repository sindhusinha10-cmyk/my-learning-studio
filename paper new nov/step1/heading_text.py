"""One text normalisation for every Step 1 heading and title.

A heading read out of a PDF carries typesetting that is not part of the
chapter name. Two kinds reached the accepted artifacts and had to be repaired:

  - Wingdings and Symbol bullets. A printed bullet is stored in the Private Use
    Area (U+F000..U+F8FF), so a contents line arrives as
    '\\uf0b7 Gian Kaur Case 1996'. The bullet is decoration, not text.
  - Latin ligatures. 'O\\ufb03ce' is the single glyph a typesetter uses for
    'Office', so a heading reads 'Prime Minister's O\\ufb03ce'. NFKC folds the
    ligature back to the letters it stands for.

Both are removed here, once, so the extractor, the skeleton builder and the
deduplication key cannot disagree about what a heading says. Nothing else is
touched: case, numbering and punctuation are left for the caller, because a
title that is stored for a reader and a title that is only compared are
normalised differently.

The module is stdlib only and holds no state.
"""
import re
import unicodedata

# Private Use Area. Wingdings and Symbol bullets live here, and no real heading
# text does. The whole block is dropped rather than a list of the three bullets
# seen in this corpus, because the next book will use a different codepoint.
PUA_RE = re.compile('[\ue000-\uf8ff]')

# A bullet can be followed by a space or sit glued to the first word. Both are
# handled by dropping the codepoint and then collapsing whitespace.
_SPACE_RE = re.compile(r'\s+')


def strip_pua(text):
    """The text with every Private Use Area codepoint removed."""
    return PUA_RE.sub('', str(text or ''))


def fold_ligatures(text):
    """The text with compatibility ligatures folded to their letters.

    NFKC is applied only when the string actually holds a ligature or another
    compatibility character, so ordinary headings are returned unchanged and a
    heading that legitimately contains a fullwidth or superscript form is not
    silently rewritten.
    """
    value = str(text or '')
    if not value:
        return value
    if any(unicodedata.category(ch) == 'Lo' and 0xFB00 <= ord(ch) <= 0xFB06
           for ch in value):
        return unicodedata.normalize('NFKC', value)
    return value


def clean_heading(text):
    """A heading with PUA bullets removed, ligatures folded and spaces collapsed.

    This is the one function every Step 1 module calls before a heading is
    stored, compared or deduplicated. It does not strip numbering, punctuation
    or a dot leader: those are the caller's rules and they differ between the
    stored title and the comparison key.
    """
    value = fold_ligatures(strip_pua(text))
    return _SPACE_RE.sub(' ', value).strip()
