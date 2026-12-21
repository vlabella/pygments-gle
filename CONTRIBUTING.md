# Contributing

Contributions and bug reports are welcome. Include a small GLE example that
demonstrates the issue and the expected Pygments token types.

1. Create a Python virtual environment.
2. Run `python -m pip install -e ".[test]"`.
3. Add or update a test in `tests/test_lexer.py` and/or a fixture.
4. Run `python -m pytest -q`.
5. Open a pull request describing the behavior change.

Keep lexer changes focused and avoid coupling the lexer to MkDocs or CSS.
The goal is eventual compatibility with the upstream Pygments lexer layout.
