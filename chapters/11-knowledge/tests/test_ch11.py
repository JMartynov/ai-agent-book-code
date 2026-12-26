"""Chapter 11: both failures of the first search happen outside the ranking."""

from __future__ import annotations

from ch11 import search_v1, search_v2
from ch11.articles import ARTICLES, FORM, Article
from ch11.baseline import hits
from ch11.search_v1 import match
from ch11.store import build

TODAY = "2026-12-01"
PLAIN = "The export stops halfway"

# The first version


def test_filtering_after_the_search_can_return_nothing() -> None:
    db = build(ARTICLES)

    assert search_v1.search(db, PLAIN, "support") == []


def test_form_labels_use_up_the_first_query() -> None:
    words = search_v1.query_words(FORM)

    assert len(words) == search_v1.MAX_WORDS
    assert "export" not in words


# Filter first


def test_the_allowed_article_is_found_behind_foreign_ones() -> None:
    db = build(ARTICLES)

    assert search_v2.search(db, PLAIN, "support", TODAY) == ["S1"]


def test_another_team_never_gets_a_private_article() -> None:
    db = build([Article("B1", "billing", "Price list", "Prices of all plans.")])

    assert search_v2.search(db, "price list", "support", TODAY) == []


def test_a_draft_is_not_found() -> None:
    db = build([Article("S8", "support", "Export", "A guess.", status="draft")])

    assert search_v2.search(db, "export", "support", TODAY) == []


def test_an_outdated_article_is_not_found() -> None:
    old = Article("S7", "support", "Export", "Old menu.", valid_to="2025-06-30")

    assert search_v2.search(build([old]), "export", "support", TODAY) == []


def test_a_replaced_article_loses_even_with_better_words() -> None:
    db = build(ARTICLES)
    question = "How do I reset my password?"

    assert search_v1.search(db, question, "support")[0] == "S5"
    assert search_v2.search(db, question, "support", TODAY) == ["S6"]


# The words of the query


def test_the_description_of_a_form_is_searched() -> None:
    db = build(ARTICLES)

    assert search_v2.search(db, FORM, "support", TODAY) == ["S1"]


def test_a_description_with_two_lines_is_searched_completely() -> None:
    form = "Name: Ada\nWhat happened: Hello,\nthe export stops halfway"

    assert "halfway" in search_v2.query_words(form)


def test_the_query_language_in_a_question_is_plain_text() -> None:
    db = build(ARTICLES)

    assert search_v2.search(db, 'export" NOT (halfway', "support", TODAY) == ["S1"]


def test_quotes_turn_an_operator_into_a_word() -> None:
    db = build(ARTICLES)
    query = "SELECT count(*) FROM words WHERE words MATCH ?"

    assert db.execute(query, (match(["NOT"]),)).fetchone() == (0,)


def test_a_question_of_common_words_finds_nothing() -> None:
    assert search_v2.search(build(ARTICLES), "how do I", "support", TODAY) == []


# What stays open


def test_the_count_separates_a_miss_from_a_wrong_article() -> None:
    db = build(ARTICLES)

    first = hits(lambda text: search_v1.search(db, text, "support"))
    second = hits(lambda text: search_v2.search(db, text, "support", TODAY))

    assert first == {"wrong article": 3, "nothing found": 2}
    assert second == {"right": 4, "nothing found": 1}


def test_two_valid_articles_that_disagree_are_reported() -> None:
    found = search_v2.search(build(ARTICLES), "refund period", "support", TODAY)

    assert search_v2.disagree(found) == {"refund period": {"14 days", "30 days"}}


def test_a_form_without_a_description_finds_nothing() -> None:
    assert search_v2.query_words("Name: Ada\nWhat happened:") == []


def test_other_words_for_the_same_problem_are_missed() -> None:
    assert search_v2.search(build(ARTICLES), "I cannot sign in", "support", TODAY) == []


def test_foreign_articles_can_change_the_order() -> None:
    """The score counts the words of all articles, also of those that are filtered."""
    ours = [
        Article("S1", "support", "Export", "red blue"),
        Article("S2", "support", "Printer", "red blue"),
    ]
    exports = Article("B1", "billing", "Export", "red blue")
    printers = Article("B2", "billing", "Printer", "red blue")

    with_exports = search_v2.search(
        build([*ours, exports, exports]), "export printer", "support", TODAY
    )
    with_printers = search_v2.search(
        build([*ours, printers, printers]), "export printer", "support", TODAY
    )

    assert with_exports == ["S2", "S1"]
    assert with_printers == ["S1", "S2"]
