import app.hello as hello
import pytest

class TestMain():
    def test_happy_path_true(self):
        result = hello.test_function(1)
        assert result is True
    
    def test_happy_path_false(self):
        result = hello.test_function(0)
        assert result is False

    def test_happy_path_error(self):
        result = hello.test_function('banana')
        assert result == 'Unknown error'


class TestAmount():
    def test_positive_amount(self, monkeypatch: pytest.MonkeyPatch):
        monkeypatch.setattr('builtins.input', lambda _: 2)
    
        i = hello.query_amount()
        assert i == 2

    def test_erroneous_amount(self, monkeypatch: pytest.MonkeyPatch, capsys):
        user_inputs = iter(['bob', '1'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))
    
        hello.query_amount()

        captured = capsys.readouterr()

        assert "Please enter a valid number" in captured.out


    def test_invalid_amount(self, monkeypatch: pytest.MonkeyPatch, capsys):
        user_inputs = iter(['-1', '1'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))
    
        hello.query_amount()

        captured = capsys.readouterr()

        assert "Please enter a number greater than 0" in captured.out

        

