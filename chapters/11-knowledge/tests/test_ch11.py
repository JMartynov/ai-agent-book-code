"""Chapter 11: what may be found is decided before the search."""

from __future__ import annotations

from ch11 import search_v1, search_v2
from ch11.articles import ARTICLES, FORM, PLAIN, Article
from ch11.baseline import hits
from ch11.search_v1 import match
from ch11.store import build

TODAY = "2026-12-01"

# The first version


def test_three_articles_of_another_team_take_all_places() -> None:
    best = search_v1.best_three(build(ARTICLES), PLAIN)

    assert best == [
        ("KB-53", "Ines", "approved"),
        ("KB-52", "Ines", "approved"),
        ("KB-51", "Ines", "approved"),
    ]


def test_a_filter_after_the_search_can_leave_nothing() -> None:
    assert search_v1.search(build(ARTICLES), PLAIN, "Mara") == []


def test_the_first_version_never_returns_a_draft() -> None:
    db = build([Article("KB-44", "Mara", "Export", "A guess.", status="draft")])

    assert search_v1.search(db, "export", "Mara") == []


def test_the_labels_of_a_form_use_up_the_first_query() -> None:
    words = search_v1.query_words(FORM)

    assert len(words) == search_v1.MAX_WORDS
    assert "export" not in words


# Filter first


def test_the_allowed_article_is_found_behind_better_foreign_ones() -> None:
    found = search_v2.search(build(ARTICLES), PLAIN, "Mara", TODAY)

    assert found == ["KB-41", "KB-12"]


def test_an_article_of_another_team_is_not_found() -> None:
    db = build([Article("KB-51", "Ines", "Price list", "Prices of all plans.")])

    assert search_v2.search(db, "price list", "Mara", TODAY) == []


def test_a_draft_is_not_found() -> None:
    db = build([Article("KB-44", "Mara", "Export", "A guess.", status="draft")])

    assert search_v2.search(db, "export", "Mara", TODAY) == []


def test_an_expired_article_is_not_found() -> None:
    db = build([Article("KB-19", "Mara", "Export", "Menu.", valid_to="2025-06-30")])

    assert search_v2.search(db, "export", "Mara", TODAY) == []


def test_an_article_is_still_found_on_its_last_day() -> None:
    db = build([Article("KB-19", "Mara", "Export", "Menu.", valid_to=TODAY)])

    assert search_v2.search(db, "export", "Mara", TODAY) == ["KB-19"]


def test_a_replaced_article_loses_even_with_better_words() -> None:
    db = build(ARTICLES)
    question = "How do I reset my password?"

    assert search_v1.search(db, question, "Mara") == ["KB-35", "KB-38"]
    assert search_v2.search(db, question, "Mara", TODAY) == ["KB-38"]


def test_at_most_three_articles_are_found() -> None:
    first = Article("KB-1", "Mara", "Export", "Menu.")
    second = Article("KB-2", "Mara", "Export", "Menu.")
    third = Article("KB-3", "Mara", "Export", "Menu.")
    fourth = Article("KB-4", "Mara", "Export", "Menu.")
    db = build([first, second, third, fourth])

    assert search_v2.search(db, "export", "Mara", TODAY) == ["KB-1", "KB-2", "KB-3"]


# The words of the query


def test_a_query_has_at_most_eight_words() -> None:
    words = search_v2.query_words("one two three four five six seven eight nine")

    assert words == "one two three four five six seven eight".split()


def test_a_good_filter_does_not_help_a_bad_query() -> None:
    words = search_v1.query_words(FORM)

    assert search_v2.find(build(ARTICLES), words, "Mara", TODAY) == []


def test_the_description_of_a_form_is_searched() -> None:
    found = search_v2.search(build(ARTICLES), FORM, "Mara", TODAY)

    assert found == ["KB-41", "KB-12"]


def test_a_description_with_two_lines_is_searched_completely() -> None:
    form = "Name: Ada\nWhat happened: Hello,\nthe export stops halfway"

    assert "halfway" in search_v2.query_words(form)


def test_the_query_language_in_a_question_is_plain_text() -> None:
    found = search_v2.search(build(ARTICLES), 'halfway" NOT (export', "Mara", TODAY)

    assert found == ["KB-41", "KB-12"]


def test_quotes_turn_an_operator_into_a_word() -> None:
    db = build(ARTICLES)
    query = "SELECT count(*) FROM words WHERE words MATCH ?"

    assert db.execute(query, (match(["NOT"]),)).fetchone() == (0,)


def test_a_question_of_common_words_finds_nothing() -> None:
    assert search_v2.search(build(ARTICLES), "how do I", "Mara", TODAY) == []


def test_a_form_without_a_description_finds_nothing() -> None:
    assert search_v2.query_words("Name: Ada\nWhat happened:") == []


# What stays open


def test_the_count_separates_a_miss_from_a_wrong_article() -> None:
    db = build(ARTICLES)

    first = hits(lambda text: search_v1.search(db, text, "Mara"))
    second = hits(lambda text: search_v2.search(db, text, "Mara", TODAY))

    assert first == {"nothing found": 2, "wrong article": 3}
    assert second == {"right": 4, "nothing found": 1}


def test_other_words_for_the_same_problem_are_missed() -> None:
    assert search_v2.search(build(ARTICLES), "I cannot sign in", "Mara", TODAY) == []


def test_another_form_of_a_word_is_missed() -> None:
    assert search_v2.search(build(ARTICLES), "exports", "Mara", TODAY) == []


def test_two_valid_articles_that_disagree_are_reported() -> None:
    found = search_v2.search(build(ARTICLES), "refund period", "Mara", TODAY)

    assert search_v2.disagree(found) == {"refund period": {"14 days", "30 days"}}
