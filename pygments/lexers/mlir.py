"""
    pygments.lexers.mlir
    ~~~~~~~~~~~~~~~~~~~~

    Lexers for MLIR (Multi-Level Intermediate Representation).

    :copyright: Copyright 2006-2025 by the Pygments team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

from pygments.lexer import RegexLexer, include, bygroups, using, this
from pygments.token import (
    Text,
    Name,
    String,
    Comment,
    Punctuation,
    Keyword,
    Whitespace,
    Literal,
)

__all__ = ["MLIRLexer"]


class MLIRLexer(RegexLexer):
    """
    For MLIR (Multi-Level Intermediate Representation) code.

    MLIR is a compiler infrastructure developed as part of the LLVM project
    that provides a flexible intermediate representation for optimizing
    compiler transformations.
    """

    name = "MLIR"
    url = "https://mlir.llvm.org/"
    aliases = ["mlir"]
    filenames = ["*.mlir"]
    mimetypes = ["text/x-mlir"]
    version_added = "2.19"

    tokens = {
        "whitespace": [
            (r"\n", Text),
            (r"\s+", Text),
            (r"\\\n", Text),  # line continuation
        ],
        "root": [
            include("whitespace"),
            include("string"),
            include("comment"),
            include("punctuation"),
            include("number"),
            include("top_level_entity"),
        ],
        "comment": [(r"//.*$", Comment)],
        "number": [
            (r"[0-9]+\.[0-9]*([eE][+-]?[0-9]+)?", Literal.Number),
            (r"0x[0-9a-fA-F]+", Literal.Number),
            (r"[0-9]+", Literal.Number),
        ],
        "punctuation": [
            (r"[(){}\[\],.:=<>@#%!?\-+*/&|~]", Punctuation),
        ],
        "string": [
            (r'"', Punctuation, "inside_string"),  # Opening quote
        ],
        "inside_string": [
            (r"\n", Text),
            (r'\\[nt"]', String.Escape),
            (r'"', Punctuation, "#pop"),  # Closing quote
            (r".", String),  # String content
        ],
        "top_level_entity": [
            # Block labels (must come before general punctuation)
            (r"\^[\w\d_$.-]+", Keyword.Control),
            # SSA values
            (r"%[\w.$:#]+", Name.Variable),
            # Type references
            (r"![\w.$\-]+", Name.Type),
            # Attribute references
            (r"#[\w.$\-]+", Name.Constant),
            # Function references
            (r"@[\w+$\-.]*", Name.Function),
            # Operations and identifiers
            (r"[\w.$\-]+", Keyword),
        ],
    }
