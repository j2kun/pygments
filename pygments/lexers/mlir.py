"""
    pygments.lexers.mlir
    ~~~~~~~~~~~~~~~~~~~~

    Lexers for MLIR (Multi-Level Intermediate Representation).

    :copyright: Copyright 2006-2025 by the Pygments team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

from pygments.lexer import RegexLexer, include, bygroups, using, this
from pygments.token import (
    Comment,
    Keyword,
    Literal,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Text,
    Whitespace,
)

__all__ = ["MLIRLexer"]


# Based on the EBNF syntax at https://mlir.llvm.org/docs/LangRef/

comment = (r"//.*$", Comment)

# Common syntax https://mlir.llvm.org/docs/LangRef/#common-syntax
hexadecimal_literal = (r"0x[0-9a-fA-F]+", Number.Hex)
float_literal = (r"[-+]?[0-9]+\.[0-9]*([eE][-+]?[0-9]+)?", Number.Float)
decimal_literal = (r"[0-9]+", Number.Integer)
id_punct = (r"[$._-]", Punctuation)
whitespace = (
    (r"\n", Text),
    (r"\s+", Text),
    (r"\\\n", Text),  # line continuation
)
string = ((r'"', Punctuation, "inside_string"),)  # Opening quote
inside_string = (
    (r"\n", Text),
    (r'\\[nt"]', String.Escape),
    (r'"', Punctuation, "#pop"),  # Closing quote
    (r".", String),  # String content
)

# top level productions https://mlir.llvm.org/docs/LangRef/#top-level-productions
top_level = (
    include("operation"),
    include("attribute_alias_def"),
    include("type_alias_def"),
)

# identifiers and keywords https://mlir.llvm.org/docs/LangRef/#identifiers-and-keywords
bare_identifier = (r"[a-zA-Z_][a-zA-Z0-9_$.]*", Name)
suffix_id = (
    (r"[0-9]+", Name.Variable, "#pop"),
    (r"[a-zA-Z$._\-][a-zA-Z$._\-0-9]*", Name.Variable, "#pop"),
)
value_id = (
    (r"%", Name.Variable),
    include("suffix_id"),
    (r"", String, "#pop"),
)
value_use = (
    include("value_id"),
    (r"(#[0-9]+)?", Name.Variable, "#pop"),
)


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
        "root": [
            # include("whitespace"),
            # include("comment"),
            # testing
            include("value_use"),
            # include("top_level_entity"),
        ],
        # "whitespace": whitespace,
        # "comment": comment,
        "value_use": value_use,
        "value_id": value_id,
        "suffix_id": suffix_id,
    }


#    tokens = {
#        "root": [
#            include("whitespace"),
#            include("string"),
#            include("comment"),
#            include("top_level_entity"),
#        ],
#        "number": [
#            (
#                r"(\W)?([0-9]+\.[0-9]*)([eE][+-]?[0-9]+)?",
#                Literal.Number,
#            ),
#            (
#                r"([\W])?(0x[0-9a-zA-Z]+)",
#                bygroups(Punctuation, Literal.Number),
#            ),
#            (r"([\Wx])?([0-9]+)", bygroups(Punctuation, Literal.Number)),
#        ],
#        "string": [
#            (r'"', Punctuation, "inside_string"),  # Opening quote
#        ],
#        "inside_string": [
#            (r"\n", Text),
#            (r'\\[nt"]', String.Escape),
#            (r'"', Punctuation, "#pop"),  # Closing quote
#            (r".", String),  # String content
#        ],
#        "top_level_entity": [
#            include("attribute_alias_def"),
#            include("type_alias_def"),
#            include("operation_body"),
#            include("operation"),
#        ],
#        "attribute_alias_def": [
#            (
#                r"^(\s*)(#\w+)\b(\s+)(=)(\s+)",
#                bygroups(
#                    Whitespace, Name.Constant, Whitespace, Punctuation, Whitespace
#                ),
#                "attribute_value",
#            )
#        ],
#        "type_alias_def": [
#            (
#                r"^(\s*)(!\w+)\b(\s+)(=)(\s+)",
#                bygroups(Whitespace, Name.Type, Whitespace, Punctuation, Whitespace),
#            )
#        ],
#        "operation": [
#            # an operation with at least one result
#            (
#                r"^(\s*)(%[%\w:,\s]+)(\s+)(=)(\s+)([\w.$\-]+)\b",
#                bygroups(
#                    Whitespace,
#                    using(this, state="ssa_value"),
#                    Whitespace,
#                    Punctuation,
#                    Whitespace,
#                    Name.Variable,
#                ),
#            ),
#            # an operation with no results
#            (r"^\s*([\w.$\-]+)\b(?=[^<:])", Name.Variable),
#        ],
#        "operation_body": [
#            include("operation"),
#            (r"{\s*(?=%|\/|\^)", Punctuation, "inside_region_body_or_attr_dict"),
#            (r"{\s*(?=[^}]*$)", Punctuation, "inside_region_body_or_attr_dict"),
#            (r"{\s*(?=%)", Punctuation, "inside_region_body_or_attr_dict"),
#            (r"{\s*(?=.*$)", Punctuation, "inside_region_body_or_attr_dict"),
#            include("comment"),
#            include("ssa_value"),
#            include("block"),
#            include("attribute_value"),
#            include("bare_identifier"),
#        ],
#        "inside_region_body_or_attr_dict": [
#            include("operation_body"),
#            (r"}", Punctuation, "#pop"),
#        ],
#        "attribute_dictionary_body": [
#            include("comment"),
#            include("string"),
#            include("attribute_value"),
#            (r"(%)?\b([\w.\-$:0-9]+)\b\s*(?=[=,}])", Name.Variable),
#            (r"}", Punctuation, "#pop"),
#        ],
#        "attribute_value": [
#            include("number"),
#            (r"\b(false|true|unit)\b", Name.Constant),
#            (r"(@[\w+$\-.]*)", Name.Function),
#            (r"#[\w$\-.]+\b", Name.Constant),
#            (
#                r"\b(affine_map|affine_set)(\s*)(<)",
#                bygroups(Name.Constant, Whitespace, Punctuation),
#                "inside_affine_map_set",
#            ),
#            (
#                r"\b(dense|opaque|sparse)(\s*)(<)",
#                bygroups(Name.Constant, Whitespace, Punctuation),
#                "inside_dense_opaque_sparse",
#            ),
#            (
#                r"\[",
#                Punctuation,
#                "inside_square_brackets",
#            ),
#            (
#                r"{",
#                Punctuation,
#                "inside_attribute_dictionary_body",
#            ),
#            (r"(@[\w+$\-.]*)", Name.Function),
#            (
#                r"(#[\w$\-.]+)(<)",
#                bygroups(Name.Constant, Punctuation),
#                "inside_hash",
#            ),
#            include("type_value"),
#            (
#                r"<",
#                Punctuation,
#                "inside_angle",
#            ),
#        ],
#        "inside_affine_map_set": [
#            (r"\b(ceildiv|floordiv|mod|symbol)\b", Name.Function),
#            (r"\b([\w\.\$\-]+)\b", Name.Variable),
#            include("number"),
#            (r"\)>", Punctuation, "#pop"),
#        ],
#        "inside_dense_opaque_sparse": [
#            include("attribute_value"),
#            (r">", Punctuation, "#pop"),
#        ],
#        "inside_square_brackets": [
#            include("attribute_value"),
#            include("operation_body"),
#            (r"\]", Punctuation, "#pop"),
#        ],
#        "inside_attribute_dictionary_body": [
#            include("attribute_dictionary_body"),
#            include("operation_body"),
#            (r"\]", Punctuation, "#pop"),
#        ],
#        "inside_hash": [
#            include("attribute_value"),
#            (r"->|>=", Punctuation),
#            include("bare_identifier"),
#            (r">", Punctuation, "#pop"),
#        ],
#        "inside_angle": [
#            include("attribute_value"),
#            include("bare_identifier"),
#            (r">", Punctuation, "#pop"),
#        ],
#        "type_value": [
#            (r"(\![\w\$\-\.]+)<", Name.Type, "inside_hash"),
#            (r"\![\w\$\-\.]+\b", Name.Type),
#            (r"(complex|memref|tensor|tuple|vector)<", Name.Type, "inside_type"),
#            (
#                r"(x)?(bf16|f16|f32|f64|f80|f128|index|none|[us]?i[0-9]+)",
#                bygroups(Punctuation, Name.Type),
#            ),
#        ],
#        "inside_type": [
#            (r"([?x0-9\[\]]+)", bygroups(using(this, state="number"))),
#            include("attribute_value"),
#            (r"->|>=", Punctuation),
#            include("bare_identifier"),
#            (r">", Punctuation, "#pop"),
#        ],
#        "ssa_value": [(r"%[\w.$#]+", Name.Variable)],
#        "bare_identifier": [(r"\b([\w.$\-]+)\b", Keyword)],
#        "block": [(r"\^[\w\d_$.-]+", Keyword.Control)],
#    }
