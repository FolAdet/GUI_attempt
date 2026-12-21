
import pytest
from userChoice import user_choice


# Test all valid uppercase inputs
@pytest.mark.parametrize("choice", ["A", "B", "C", "D"])
def test_valid_choice(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _: choice)

    assert user_choice() == choice


# Test lowercase inputs
@pytest.mark.parametrize("choice", ["a", "b", "c", "d"])
def test_lowercase_choice(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _: choice)

    assert user_choice() == choice.upper()


# Test inputs containing whitespace
@pytest.mark.parametrize("choice", [" A ", " B ", " c ", " d "])
def test_whitespace_choice(monkeypatch, choice):
    monkeypatch.setattr("builtins.input", lambda _: choice)

    assert user_choice() == choice.strip().upper()


# Test an invalid input followed by a valid input
def test_invalid_choice(monkeypatch, capsys):
    inputs = iter(["X", "A"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert user_choice() == "A"

    output = capsys.readouterr().out

    assert "INVALID INPUT. TRY AGAIN" in output


# Test multiple invalid inputs
def test_multiple_invalid_choices(monkeypatch, capsys):
    inputs = iter(["X", "Y", "Z", "B"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert user_choice() == "B"

    output = capsys.readouterr().out

    assert output.count("INVALID INPUT. TRY AGAIN") == 3


# Test empty input
def test_empty_choice(monkeypatch, capsys):
    inputs = iter(["", "C"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert user_choice() == "C"

    output = capsys.readouterr().out

    assert "INVALID INPUT. TRY AGAIN" in output


# Test numerical input
def test_numerical_choice(monkeypatch, capsys):
    inputs = iter(["123", "D"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert user_choice() == "D"

    output = capsys.readouterr().out

    assert "INVALID INPUT. TRY AGAIN" in output
