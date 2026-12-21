# pygments-gle

Pygments syntax highlighting for **GLE (Graphics Layout Engine)** scripts and include files.

This is a standalone Pygments lexer plugin for use in MkDocs, Python applications,
and the `pygmentize` command-line utility. The lexer can later be proposed for
inclusion in upstream Pygments.

## Install

From a local checkout:

```sh
python -m pip install .
```

For development:

```sh
python -m pip install -e ".[test]"
```

Directly from GitHub (after publishing this repository):

```sh
python -m pip install git+https://github.com/vlabella/pygments-gle.git
```

## Use

```sh
pygmentize -l gle examples/hello_world.gle
pygmentize -L lexers
python -c "from pygments.lexers import get_lexer_by_name; print(get_lexer_by_name('gle'))"
```

In Markdown with a Pygments-backed highlighter:

````markdown
```gle
size 10 10
set font ss
amove 1 1
circle 2 fill blue
```
````

## MkDocs

Install this package **in the same Python environment** used to run MkDocs.
Your Markdown extension or exporter must actually use Pygments for highlighting;
this plugin does not switch an existing Highlight.js configuration to Pygments.
For example, a Python-Markdown `codehilite` setup can use installed Pygments lexers.

## Language metadata

- Lexer class: `pygments_gle.lexer.GLELexer`
- Alias: `gle`
- Filename patterns: `*.gle`, `*.GLE`, `*.gli`, `*.GLI`
- MIME type: `text/x-gle`

## Testing

```sh
python -m pip install -e ".[test]"
python -m pytest -q
```

CI tests installation, registration, and tokenization on multiple Python versions.

## Upstream contribution

The lexer implementation is deliberately kept in one file,
`src/pygments_gle/lexer.py`, to simplify moving it into `pygments/lexers/gle.py`
when submitting to Pygments. Upstream also requires tests in its own format.

## License

BSD 2-Clause. See [LICENSE](LICENSE).
