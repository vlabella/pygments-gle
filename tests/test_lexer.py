"""Focused regression and plugin integration tests."""
from pathlib import Path
import pytest
from pygments import lex
from pygments.lexers import get_lexer_by_name, get_lexer_for_filename
from pygments.token import Comment, Keyword, Name, Number, String
from pygments_gle import GLELexer

FIXTURES = Path(__file__).parent / "fixtures"

def tokens(source):
    return list(lex(source, GLELexer()))

def test_plugin_registration():
    assert isinstance(get_lexer_by_name("gle"), GLELexer)

@pytest.mark.parametrize("filename", ["example.gle", "example.GLE", "library.gli", "library.GLI"])
def test_filename_detection(filename):
    assert isinstance(get_lexer_for_filename(filename), GLELexer)

def test_comments():
    assert (Comment.Single, "! comment") in tokens("! comment\n")

def test_keywords_case_insensitive():
    assert (Keyword.Reserved, "SIZE") in tokens("SIZE 10 10\n")

def test_function():
    assert (Name.Builtin, "sin") in tokens("x = sin(2)\n")

def test_strings_and_numbers():
    result = tokens('name$ = "hello"\nx = 2.5\n')
    assert (String.Double, '"hello"') in result
    assert (Number.Float, '2.5') in result

def test_graph_block():
    result = tokens("begin graph\nend graph\n")
    assert (Name.Class, "graph") in result
    assert (Keyword.Reserved, "begin") in result

@pytest.mark.parametrize("path", sorted(FIXTURES.glob("*.gle")), ids=lambda p: p.name)
def test_fixture_text_is_preserved(path):
    source = path.read_text(encoding="utf-8")
    assert "".join(value for _, value in tokens(source)) == source

def test_mime_is_specific_to_gle():
    assert "text/x-gle" in GLELexer.mimetypes
    assert "text/plain" not in GLELexer.mimetypes
