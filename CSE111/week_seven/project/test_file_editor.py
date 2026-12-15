import pytest
from file_editor import read_file, count_words

def test_read_file(tmp_path):

    # Test TXT file
    txt_file = tmp_path / "sample.txt"
    txt_file.write_text("Python is fun. Python is easy!")

    result = read_file(txt_file, "txt")

    assert result == {
        "Python": 2,
        "is": 2,
        "fun": 1,
        "easy": 1
    }

    # Test CSV file
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text("Python,Programming\nPython,Learning")

    result = read_file(csv_file, "csv")

    assert result == {
        "Python": 2,
        "Programming": 1,
        "Learning": 1
    }


def test_count_words():

    words = {}

    # First test
    count_words("Python is fun. Python is easy!", words)

    assert words == {
        "Python": 2,
        "is": 2,
        "fun": 1,
        "easy": 1
    }

    # Second test
    words = {}

    count_words("Java is fun. Java is powerful!", words)

    assert words == {
        "Java": 2,
        "is": 2,
        "fun": 1,
        "powerful": 1
    }
pytest.main(["-v", "--tb=line", "-rN", __file__])

