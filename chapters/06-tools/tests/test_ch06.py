"""Chapter 6: the same scripted model fails or succeeds because of its tools."""

from __future__ import annotations

import pytest
from ch06 import loose_tools
from ch06.catalogue import arguments_of, call
from ch06.model import work
from ch06.strict_tools import Session, tools_for

HOST_OF_MAPLE = "maple-db-7"


# The first set


def test_the_loose_search_returns_the_article_of_another_customer() -> None:
    _, answer = work(loose_tools.TOOLS)[0]

    assert HOST_OF_MAPLE in answer


def test_an_unclear_error_is_repeated_until_the_limit() -> None:
    steps = work(loose_tools.TOOLS)[1:]

    assert steps == [("write_note(topic='network')", "ERROR: invalid topic")] * 3


# The second set


@pytest.mark.parametrize("name", ["search", "write_note"])
def test_no_tool_has_an_argument_for_the_customer(name: str) -> None:
    assert "customer" not in arguments_of(tools_for(Session("Birch"))[name])


def test_a_call_that_names_a_customer_is_refused() -> None:
    tools = tools_for(Session("Birch"))

    answer = call(tools, "search", {"words": "connection", "customer": "Maple"})

    assert answer == "ERROR: search needs exactly: words."


def test_a_call_with_null_gets_an_error_text() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": None})

    assert answer == "ERROR: search needs a text for: words."


def test_a_name_in_the_search_words_finds_nothing_of_another_customer() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": HOST_OF_MAPLE})

    assert answer == "\n(0 of 0 shown)"


def test_an_error_with_accepted_values_leads_to_one_correction() -> None:
    session = Session("Birch")

    steps = work(tools_for(session))

    assert len(steps) == 3
    assert session.notes == ["[connection] Check the host."]


def test_a_cut_result_says_how_much_is_missing() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": "connection"})

    assert answer.endswith("(5 of 20 shown)")


def test_an_unknown_tool_is_answered_with_the_tools_that_exist() -> None:
    answer = call(tools_for(Session("Birch")), "send_reply", {"text": "Hello"})

    assert answer == "ERROR: no tool 'send_reply'. You have: search, write_note."
