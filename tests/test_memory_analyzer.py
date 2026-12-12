
from app.memory.memory_analyzer import analyze_message


def test_detect_preference():
    result = analyze_message("I prefer concise explanations.")

    assert len(result) == 1
    assert result[0]["category"] == "preference"
    assert result[0]["content"] == "User prefers concise explanations."


def test_detect_goal():
    result = analyze_message("My goal is to become a solution architect.")

    assert len(result) == 1
    assert result[0]["category"] == "goal"


def test_detect_project():
    result = analyze_message("I'm building a project called Shelby.")

    assert len(result) == 1
    assert result[0]["category"] == "project"


def test_detect_professional_context():
    result = analyze_message("I'm a Flutter developer.")

    assert len(result) == 1
    assert result[0]["category"] == "professional"


def test_detect_instruction():
    result = analyze_message("Always address me as Bro.")

    assert len(result) == 1
    assert result[0]["category"] == "instruction"


def test_detect_multiple_memories():
    result = analyze_message(
        "I'm a Flutter developer. I prefer concise explanations."
    )

    assert len(result) == 2


def test_ignore_unrelated_message():
    result = analyze_message("What's the weather today?")

    assert result == []


def test_ignore_empty_message():
    assert analyze_message("") == []
    assert analyze_message("   ") == []


def test_remove_duplicate_candidates():
    result = analyze_message(
        "I prefer concise answers. I prefer concise answers."
    )

    assert len(result) == 1


def test_ignore_non_string_input():
    assert analyze_message(None) == []
