"""Splitting documents into passages (T6.2)."""

from __future__ import annotations

import pytest

from skein_drivers_search.passages import split

SAMPLES = {
    "plain": "One.\n\nTwo two.\n\nThree three three.\n",
    "windows": "One.\r\n\r\nTwo two.\r\n\r\nThree three three.\r\n",
    "headings": (
        "# Title\n\nIntro text.\n\n## Part one\nDirect text.\n\nMore text.\n\n### Deep\n\nDeep.\n"
    ),
    "long": "A first sentence. " * 40 + "\n\n" + "Short one.\n\n" + "word" * 300,
    "unicode": "Café crème. Über straße.\n\n日本語の文章です。次の文です。\n",
    "indent": "   indented start\n\n\n\n   another   \n",
    "headings only": "# A\n## B\n### C\n",
    "no final newline": "last line without a newline",
    "mixed": "para one line one\npara one line two\n\n\n# H1\ntext\n\r\nmore\rcr line\n",
}


@pytest.mark.parametrize("name", list(SAMPLES))
@pytest.mark.parametrize("limit", [1, 7, 30, 80, 400, 5000])
def test_passage_offsets_give_the_text_of_every_passage(name: str, limit: int) -> None:
    text = SAMPLES[name]
    previous = 0
    for start, stop, shown in split(text, limit):
        own = text[start:stop]
        assert start >= previous and start < stop and own.strip() == own and own
        assert shown == own or shown.endswith("\n" + own)  # only a heading line is added
        assert len(own) <= limit or limit < 1
        previous = stop


def test_passage_empty_and_blank_documents_have_none() -> None:
    assert split("", 100) == []
    assert split("   \n\n \r\n\t\n", 100) == []


def test_passage_one_short_line_is_one_passage() -> None:
    assert split("Just one line.", 100) == [(0, 14, "Just one line.")]
    assert split("Just one line.\n", 100) == [(0, 14, "Just one line.")]


def test_passage_paragraphs_are_packed_in_order_up_to_the_limit() -> None:
    text = SAMPLES["plain"]  # paragraphs of 4, 8 and 18 characters, 34 in all
    assert [(s, e) for s, e, _ in split(text, 100)] == [(0, 34)]
    assert [text[s:e] for s, e, _ in split(text, 18)] == ["One.\n\nTwo two.", "Three three three."]
    assert [text[s:e] for s, e, _ in split(text, 8)] == [
        "One.",
        "Two two.",
        "Three th",
        "ree thre",
        "e.",
    ]


def test_passage_a_paragraph_that_fits_is_never_split() -> None:
    text = "alpha beta gamma delta. epsilon zeta eta theta."
    assert [t for _, _, t in split(text, len(text))] == [text]
    assert len(split(text, len(text) - 1)) == 2


def test_passage_windows_line_endings_are_one_line_break() -> None:
    unix = [t for _, _, t in split(SAMPLES["plain"], 18)]
    windows = [t for _, _, t in split(SAMPLES["windows"], 20)]  # a blank line is 2 more
    assert [t.replace("\r\n", "\n") for t in windows] == unix
    text = "first\r\nsecond\r\n\r\nthird"
    assert [(s, e) for s, e, _ in split(text, 13)] == [(0, 13), (17, 22)]
    assert [(s, e) for s, e, _ in split(text, 8)][:2] == [(0, 5), (7, 13)]  # cut at the line break
    assert text[0:13] == "first\r\nsecond"  # the break inside a paragraph stays as it is


def test_passage_headings_of_every_level_start_a_paragraph_and_are_added_in_front() -> None:
    for level in range(1, 7):
        heading = "#" * level + " Title"
        text = f"{heading}\n\nBody one.\n\nBody two."
        passages = split(text, 12)
        assert passages[0][2] == f"{heading}"  # it starts with its own heading
        assert [p[2] for p in passages[1:]] == [f"{heading}\nBody one.", f"{heading}\nBody two."]
    assert split("####### seven\n", 50)[0][2] == "####### seven"  # not a heading: plain text
    assert split("#nospace\n", 50) == [(0, 8, "#nospace")]


def test_passage_a_heading_followed_directly_by_text_is_one_paragraph() -> None:
    text = "## Refunds\nPaid in 14 days.\n\nOther text."
    assert split(text, 100) == [(0, 40, text)]
    parts = split(text, 27)
    assert [t[s:e] for s, e, _ in parts for t in [text]] == [
        "## Refunds\nPaid in 14 days.",
        "Other text.",
    ]
    assert parts[1][2] == "## Refunds\nOther text."  # the heading is still the current one


def test_passage_a_heading_in_front_is_not_repeated_when_the_passage_starts_with_it() -> None:
    text = "# Title\n\nBody."
    assert [t for _, _, t in split(text, 7)] == ["# Title", "# Title\nBody."]
    assert split(text, 100) == [(0, 14, "# Title\n\nBody.")]


def test_passage_a_new_heading_replaces_the_old_one() -> None:
    text = "# One\n\naaa.\n\n# Two\n\nbbb."
    shown = [t for _, _, t in split(text, 6)]
    assert shown == ["# One", "# One\naaa.", "# Two", "# Two\nbbb."]


def test_passage_a_long_paragraph_is_cut_at_the_last_sentence_end_before_the_limit() -> None:
    text = "First sentence. Second one here! Third? Fourth sentence is longer than the rest."
    parts = split(text, 40)
    assert [text[s:e] for s, e, _ in parts] == [
        "First sentence. Second one here! Third?",
        "Fourth sentence is longer than the rest.",
    ]
    assert all(e - s <= 40 for s, e, _ in parts)


def test_passage_a_newline_is_a_sentence_end_too() -> None:
    text = "line one of the paragraph\nline two of the paragraph\nline three"
    parts = split(text, 30)
    assert [text[s:e] for s, e, _ in parts] == [
        "line one of the paragraph",
        "line two of the paragraph",
        "line three",
    ]


def test_passage_a_paragraph_with_no_sentence_end_is_cut_at_the_limit() -> None:
    text = "x" * 25
    assert [(s, e) for s, e, _ in split(text, 10)] == [(0, 10), (10, 20), (20, 25)]
    assert [t for _, _, t in split("a" * 10, 10)] == ["a" * 10]


def test_passage_the_pieces_of_a_cut_paragraph_cover_the_text_without_overlap() -> None:
    text = SAMPLES["long"]
    parts = split(text, 100)
    previous = 0
    covered = ""
    for start, stop, _ in parts:
        assert start >= previous
        covered += text[start:stop]
        previous = stop
    assert "".join(covered.split()) == "".join(text.split())


def test_passage_unicode_offsets_are_in_characters() -> None:
    text = SAMPLES["unicode"]
    for start, stop, _ in split(text, 15):
        assert text[start:stop] in text
    first = split(text, 100)[0]
    assert first[0] == 0 and text[first[0] : first[1]].startswith("Café crème.")


def test_passage_a_bad_limit_is_refused() -> None:
    with pytest.raises(ValueError, match="at least 1"):
        split("text", 0)
