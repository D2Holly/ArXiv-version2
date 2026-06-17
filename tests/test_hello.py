"""
a
"""
import logging
import sys
import pytest
import app.hello as hello


#Formatting how the logs will be displayed
#eg: [2026-06-16 11:55:12] DEBUG - hello.py [29]: TEST example log
formatter = logging.Formatter("[%(asctime)s] %(levelname)s - %(name)s [%(lineno)d]: %(message)s")
#setting where we'd like to save our logs, and as write mode not append
file_handler = logging.FileHandler("tests.log", mode='w')
#enable the logs to also be sent to the terminal alongside saving to file
stream_handler = logging.StreamHandler(sys.stdout)

#apply our formatting we set up earlier to both handlers
for handler in [file_handler, stream_handler]:
    file_handler.setFormatter(formatter)
    stream_handler.setFormatter(formatter)

#return a logger, creating it if nothing specified
logger = logging.getLogger()
#set default level to DEBUG instead of default WARNING
logger.setLevel(logging.DEBUG)

# clear existing handlers to prevent duplicate logs
if logger.hasHandlers():
    logger.handlers.clear()

#add our handlers to the logger object
logger.addHandler(file_handler)
logger.addHandler(stream_handler)


class TestMain():
    """
    a
    """
    def test_happy_path_true(self):
        """
        Docstring for test_happy_path_true
        
        :param self: Description
        """
        result = hello.test_function(1)
        assert result is True

    def test_happy_path_false(self):
        """
        Docstring for test_happy_path_false
        
        :param self: Description
        """
        result = hello.test_function(0)
        assert result is False

    def test_happy_path_error(self):
        """
        Docstring for test_happy_path_error
        
        :param self: Description
        """
        result = hello.test_function('banana')
        assert result == 'Unknown error'


class TestAmountInput():
    """
    a
    """
    def test_valid_amount(self, monkeypatch: pytest.MonkeyPatch):
        """
        Docstring for test_positive_amount
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        """
        monkeypatch.setattr('builtins.input', lambda _: 2)

        i = hello.query_amount()
        assert i == 2

    def test_erroneous_amount(self, monkeypatch: pytest.MonkeyPatch, capsys):
        """
        Docstring for test_erroneous_amount
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        :param capsys: Description
        """
        user_inputs = iter(['bob', '1'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

        hello.query_amount()

        captured = capsys.readouterr()

        assert "Please enter a valid number" in captured.out


    def test_invalid_amount(self, monkeypatch: pytest.MonkeyPatch, capsys):
        """
        Docstring for test_invalid_amount
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        :param capsys: Description
        """
        user_inputs = iter(['-1', '1'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

        hello.query_amount()

        captured = capsys.readouterr()

        assert "Please enter a number greater than 0" in captured.out


    def test_empty_amount(self, monkeypatch: pytest.MonkeyPatch, capsys):
        """
        Docstring for test_invalid_amount
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        :param capsys: Description
        """
        user_inputs = iter(['', None, '1'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

        hello.query_amount()

        captured = capsys.readouterr()

        assert "Please enter a valid number" in captured.out



class TestQueryInput():
    """
    a
    """
    def test_valid_query_input(self, monkeypatch: pytest.MonkeyPatch):
        """
        Docstring for test_valid_query_input
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        """
        monkeypatch.setattr('builtins.input', lambda _: "test")

        i = hello.query_topic()
        assert i == "test"

    def test_empty_query_input(self, monkeypatch: pytest.MonkeyPatch, capsys):
        """
        Docstring for test_erroneous_amount
        
        :param self: Description
        :param monkeypatch: Description
        :type monkeypatch: pytest.MonkeyPatch
        :param capsys: Description
        """
        user_inputs = iter(['', None, 'test'])
        monkeypatch.setattr('builtins.input', lambda _: next(user_inputs))

        hello.query_topic()

        captured = capsys.readouterr()

        assert "Please enter a word or phrase" in captured.out


class TestSearchParam():
    """
    a
    """
    def test_search_param(self):
        """
        Docstring for test_fake_search_param
        
        :param self: Description
        """
        result = hello.get_search_param('test', 2)
        assert result.query == 'test'
        assert result.max_results == 2
