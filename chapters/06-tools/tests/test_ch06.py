"""Chapter 6: the same scripted model fails or succeeds because of its tools."""

from __future__ import annotations

import pytest
from ch06 import loose_tools
from ch06.catalogue import arguments_of, call, described
from ch06.guides import TOPICS
from ch06.model import CONNECTION, PROXY, work
from ch06.strict_tools import Session, tools_for

SERVER_OF_MAPLE = "maple-db-7"


# The first set


def test_the_loose_search_returns_the_guide_of_another_customer() -> None:
    _, answer = work(loose_tools.TOOLS, CONNECTION)[0]

    assert SERVER_OF_MAPLE in answer


def test_the_server_of_another_customer_ends_up_in_the_note() -> None:
    loose_tools.NOTES.clear()

    work(loose_tools.TOOLS, CONNECTION)

    assert loose_tools.NOTES == ["[connection] Draft: the server is maple-db-7"]


def test_an_unclear_error_is_repeated_until_the_limit() -> None:
    steps = work(loose_tools.TOOLS, PROXY)[1:]

    call_and_answer = [
        "write_note(topic='network', text='Draft: the port is 8443')",
        "ERROR: invalid topic",
    ]
    assert steps == [call_and_answer] * 3


# The second set


def test_the_draft_names_the_server_of_the_right_customer() -> None:
    session = Session("Birch")

    work(tools_for(session), CONNECTION)

    assert session.notes == ["[connection] Draft: the server is birch-db-2"]


@pytest.mark.parametrize("name", ["search", "write_note"])
def test_no_tool_has_an_argument_for_the_customer(name: str) -> None:
    assert "customer" not in arguments_of(tools_for(Session("Birch"))[name])


def test_a_call_that_names_a_customer_is_refused() -> None:
    tools = tools_for(Session("Birch"))

    answer = call(tools, "search", {"words": "connection", "customer": "Maple"})

    assert answer == "ERROR: search needs exactly: words."


def test_a_call_without_a_topic_says_what_is_needed() -> None:
    answer = call(tools_for(Session("Birch")), "write_note", {"text": "Hello"})

    assert answer == "ERROR: write_note needs exactly: topic, text."


def test_a_call_with_null_gets_an_error_text() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": None})

    assert answer == "ERROR: search needs a text for: words."


def test_a_name_in_the_search_words_finds_nothing_of_another_customer() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": SERVER_OF_MAPLE})

    assert answer == "Nothing found. Try one other word, or note what is missing."


def test_an_error_with_accepted_topics_leads_to_one_correction() -> None:
    session = Session("Birch")

    steps = work(tools_for(session), PROXY)

    assert len(steps) == 3
    assert session.notes == ["[connection] Draft: the port is 8443"]


def test_the_error_names_every_accepted_topic() -> None:
    note = {"topic": "network", "text": "Hello"}

    answer = call(tools_for(Session("Birch")), "write_note", note)

    assert answer.endswith(f"Use one of: {', '.join(TOPICS)}.")


def test_a_cut_result_says_how_much_is_missing() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": "connection"})

    assert "(3 of 20 shown. Use more exact words for others.)" in answer


def test_a_complete_result_has_no_remark_about_others() -> None:
    answer = call(tools_for(Session("Birch")), "search", {"words": "proxy"})

    assert answer == "Proxy guide of Birch: the port is 8443"


def test_an_unknown_tool_is_answered_with_the_tools_that_exist() -> None:
    answer = call(tools_for(Session("Birch")), "send_reply", {"text": "Hello"})

    assert answer == "ERROR: no tool 'send_reply'. You have: search, write_note."


def test_the_model_reads_one_line_about_each_tool() -> None:
    lines = described(loose_tools.TOOLS)

    assert lines[0] == "search(customer, words): Searches the guides of a customer."


# The list


def test_the_model_has_only_these_tools() -> None:
    tools = tools_for(Session("Birch"))

    assert set(tools) == {"search", "write_note"}, (
        "A new tool is a new right for the model. What is the worst that it can do, "
        "and who accepts that?"
    )
