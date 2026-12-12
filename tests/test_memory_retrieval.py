
from app.memory.memory_repository import create_memory, archive_memory
from app.memory.memory_retrieval import retrieve_relevant_memories


def test_retrieve_matching_memory():
    memory = create_memory(
        "User is a Flutter developer.",
        "professional",
    )

    results = retrieve_relevant_memories("Tell me about Flutter development.")

    assert len(results) == 1
    assert results[0]["id"] == memory["id"]


def test_retrieve_multiple_relevant_memories():
    first = create_memory(
        "User is a Flutter developer.",
        "professional",
    )
    second = create_memory(
        "User is learning Python.",
        "goal",
    )

    results = retrieve_relevant_memories("Flutter and Python development")

    result_ids = [item["id"] for item in results]

    assert first["id"] in result_ids
    assert second["id"] in result_ids


def test_ignore_unrelated_memories():
    create_memory("User enjoys collecting model cars.", "hobby")

    results = retrieve_relevant_memories("Explain database indexing.")

    assert results == []


def test_ignore_archived_memories():
    memory = create_memory(
        "User is a Flutter developer.",
        "professional",
    )

    archive_memory(memory["id"])

    results = retrieve_relevant_memories("Flutter developer")

    assert results == []


def test_respect_result_limit():
    for index in range(5):
        create_memory(
            f"User works with Python development project {index}.",
            "professional",
        )

    results = retrieve_relevant_memories("Python development", limit=2)

    assert len(results) == 2


def test_return_highest_relevance_first():
    create_memory("User likes Python.", "preference")
    create_memory("User works with Python backend development.", "professional")

    results = retrieve_relevant_memories("Python backend development")

    assert results[0]["relevance_score"] >= results[1]["relevance_score"]


def test_empty_query_returns_no_results():
    assert retrieve_relevant_memories("") == []
    assert retrieve_relevant_memories("   ") == []


def test_invalid_limit_returns_no_results():
    create_memory("User works with Python.", "professional")

    assert retrieve_relevant_memories("Python", limit=0) == []
    assert retrieve_relevant_memories("Python", limit=-1) == []


def test_query_with_only_stop_words_returns_no_results():
    create_memory("User is a Python developer.", "professional")

    assert retrieve_relevant_memories("What is it?") == []
