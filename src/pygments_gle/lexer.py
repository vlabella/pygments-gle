"""
    pygments.lexers.gle
    ~~~~~~~~~~~~~~~~~~~~~
    Lexer for GLE Graphics Layout Engine glx.sourceforge.io
    :copyright: Copyright 2022 by V. LaBella
    :license: BSD, see LICENSE for details.
"""

import re

from pygments.lexer import RegexLexer, bygroups, default, words, include
from pygments.token import Comment, Error, Keyword, Name, Number, \
    Punctuation, Operator, String, Text, Whitespace

__all__ = ['GLELexer']

class GLELexer(RegexLexer):
    """
    For
    `GLE <http://glx.sourceforge.io>`_
    source code.
    .. versionadded:: 1.0
    """

    name      = 'GLE'
    aliases   = ['gle']
    filenames = ['*.GLE', '*.gle','*.GLI', '*.gli']
    mimetypes = ['text/x-gle']
    flags     = re.IGNORECASE

    functions = (
        'abs', 'acos', 'acosh', 'acot', 'acoth', 'acsc', 'acsch', 'airy_first', 'airy_second', 'arg',
        'arg$', 'asec', 'asech', 'asin', 'asinh', 'associated_laguerre', 'associated_legendre', 'atan', 'atan2', 'atanh',
        'atn', 'bessel_first', 'bessel_modified_first', 'bessel_modified_second', 'bessel_second', 'cbrt', 'ceil', 'chebyshev_first', 'chebyshev_second', 'chr$',
        'clamp', 'clip', 'cmyk', 'codata', 'codata_uncertainty', 'codata_units', 'color_intensity', 'colorscale', 'copy', 'cos',
        'cosh', 'cot', 'coth', 'csc', 'csch', 'cvtcolor', 'cvtfont', 'cvtgray', 'cvtint', 'cvtmarker',
        'cvtrgb', 'dataxvalue', 'datayvalue', 'date$', 'derivative', 'device$', 'double_factorial', 'eof', 'erf', 'erfc',
        'eval', 'exp', 'expm1', 'factorial', 'feof', 'file$', 'fix', 'floor', 'font', 'format$',
        'gamma', 'getenv', 'height', 'hermite', 'hsl', 'hsv', 'hypot', 'int', 'integral', 'integrate',
        'is_cairo', 'is_close', 'is_close_abs', 'is_ghostscript', 'isname', 'justify', 'laguerre', 'left$', 'legendre', 'len',
        'lerp', 'linear_interpolate', 'log', 'log10', 'log1p', 'log_gamma', 'max', 'min', 'nargs', 'ndata',
        'ndatasets', 'normalize', 'not', 'num$', 'num1$', 'pageheight', 'pagewidth', 'path$', 'pointx', 'pointy',
        'pos', 'ptx', 'pty', 'random', 'render_engine', 'rgb', 'rgb255', 'rgba', 'rgba255', 'right$',
        'rnd', 'round', 'sdiv', 'sec', 'sech', 'seg$', 'sgn', 'sin', 'sinc', 'sinh',
        'slice', 'smooth', 'spherical_bessel_first', 'spherical_bessel_second', 'spherical_harmonic', 'spherical_neumann', 'sqr', 'sqrt', 'tan', 'tanh',
        'tdepth', 'theight', 'time$', 'todeg', 'torad', 'twidth', 'val', 'width', 'xbar', 'xend',
        'xg', 'xg3d', 'xgraph', 'xmax', 'xmin', 'xpos', 'xy2angle', 'yend', 'yg', 'yg3d',
        'ygraph', 'ymax', 'ymin', 'ypos'
    )


    justifications = ('tl','tc','tr','lc','cc','rc','bl','bc','br')

    keywords = (
        'abound', 'aline', 'amove', 'arc', 'arcto', 'asetpos', 'begin', 'bezier', 'bigfile', 'bitmap',
        'bitmap_info', 'box', 'call', 'circle', 'closepath', 'colormap', 'compatibility', 'curve', 'declare', 'default',
        'defcolor', 'define', 'defmarker', 'dfont', 'draw', 'ellipse', 'elliptical_arc', 'elliptical_narc', 'else', 'end',
        'exit', 'fclose', 'fgetline', 'fill', 'fopen', 'for', 'fread', 'freadln', 'from', 'ftokenizer',
        'fwrite', 'fwriteln', 'goto', 'grestore', 'gsave', 'icon', 'if', 'include', 'input', 'join',
        'margins', 'marker', 'move', 'name', 'narc', 'newpath', 'next', 'orientation', 'papersize', 'pie',
        'postscript', 'print', 'print_color', 'psbbtweak', 'pscomment', 'rbezier', 'region', 'restoredefaults', 'return', 'reverse',
        'rline', 'rmove', 'rot', 'rotate', 'rsetpos', 'save', 'scale', 'set', 'size', 'sleep',
        'stroke', 'sub', 'swap', 'tex', 'text', 'textdef', 'then', 'tiff', 'to', 'tran',
        'translate', 'until', 'while', 'write',
    )

    graph_keywords = (
        'absolute', 'adist', 'align', 'auto', 'background', 'bar', 'base', 'bicubic', 'border', 'box',
        'boxcolor', 'center', 'coldist', 'color', 'colormap', 'compact', 'data', 'discontinuity', 'dist', 'draw',
        'dsubticks', 'dticks', 'factor', 'fill', 'first', 'fit', 'font', 'format', 'from', 'ftick', 'fullsize',
        'grid', 'hei', 'horiz', 'hscale', 'interpolate', 'invert', 'just', 'justify', 'key', 'l25',
        'l25b', 'l1', 'last', 'layer', 'left', 'length', 'let', 'lfactor', 'lin', 'linfit', 'log', "logefit", "log10fit",
        'lower', 'lpos', 'lstyle', 'lwidth', 'margins', 'math', 'max', 'min', 'n1', 'names',
        'nearest', 'negate', 'noborder', 'nobox', 'nofirst', 'nolast', 'noline', 'noticks', 'notop', 'nsubticks',
        'nticks', 'off', 'offset', 'on', 'ontop', 'palette', 'pattern', 'places', 'pos', 'position', "powxfit",
        'quantile', 'right', 'rot', 'rotate', 'roundrange', 'row', 'scale', 'separator', 'shift', 'side',
        'size', 'style', 'subticks', 'symticks', 'threshold', 'ticks', 'title', 'top', 'ufactor', 'upper',
        'vscale', 'width', 'xmax', 'xmin', 'ymax', 'ymin', 'zmax', 'zmin','to','nsteps','line','mcolor',
        'msize','smooth','nomiss','svg_smooth'
    )

    colors = (
        # Standard CSS/SVG colors and GLE gray extensions
        'ALICEBLUE', 'ANTIQUEWHITE', 'AQUA', 'AQUAMARINE', 'AZURE',
        'BEIGE', 'BISQUE', 'BLACK', 'BLANCHEDALMOND', 'BLUE',
        'BLUEVIOLET', 'BROWN', 'BURLYWOOD', 'CADETBLUE', 'CHARTREUSE',
        'CHOCOLATE', 'CORAL', 'CORNFLOWERBLUE', 'CORNSILK', 'CRIMSON',
        'CYAN', 'DARKBLUE', 'DARKCYAN', 'DARKGOLDENROD', 'DARKGRAY',
        'DARKGREEN', 'DARKGREY', 'DARKKHAKI', 'DARKMAGENTA',
        'DARKOLIVEGREEN', 'DARKORANGE', 'DARKORCHID', 'DARKRED',
        'DARKSALMON', 'DARKSEAGREEN', 'DARKSLATEBLUE', 'DARKSLATEGRAY',
        'DARKSLATEGREY', 'DARKTURQUOISE', 'DARKVIOLET', 'DEEPPINK',
        'DEEPSKYBLUE', 'DIMGRAY', 'DIMGREY', 'DODGERBLUE', 'FIREBRICK',
        'FLORALWHITE', 'FORESTGREEN', 'FUCHSIA', 'GAINSBORO',
        'GHOSTWHITE', 'GOLD', 'GOLDENROD', 'GRAY',
        'GRAY1', 'GRAY5', 'GRAY10', 'GRAY20', 'GRAY30', 'GRAY40',
        'GRAY50', 'GRAY60', 'GRAY70', 'GRAY80', 'GRAY90',
        'GREEN', 'GREENYELLOW', 'GREY', 'HONEYDEW', 'HOTPINK',
        'INDIANRED', 'INDIGO', 'IVORY', 'KHAKI', 'LAVENDER',
        'LAVENDERBLUSH', 'LAWNGREEN', 'LEMONCHIFFON', 'LIGHTBLUE',
        'LIGHTCORAL', 'LIGHTCYAN', 'LIGHTGOLDENRODYELLOW', 'LIGHTGRAY',
        'LIGHTGREEN', 'LIGHTGREY', 'LIGHTPINK', 'LIGHTSALMON',
        'LIGHTSEAGREEN', 'LIGHTSKYBLUE', 'LIGHTSLATEGRAY',
        'LIGHTSLATEGREY', 'LIGHTSTEELBLUE', 'LIGHTYELLOW', 'LIME',
        'LIMEGREEN', 'LINEN', 'MAGENTA', 'MAROON', 'MEDIUMAQUAMARINE',
        'MEDIUMBLUE', 'MEDIUMORCHID', 'MEDIUMPURPLE', 'MEDIUMSEAGREEN',
        'MEDIUMSLATEBLUE', 'MEDIUMSPRINGGREEN', 'MEDIUMTURQUOISE',
        'MEDIUMVIOLETRED', 'MIDNIGHTBLUE', 'MINTCREAM', 'MISTYROSE',
        'MOCCASIN', 'NAVAJOWHITE', 'NAVY', 'OLDLACE', 'OLIVE',
        'OLIVEDRAB', 'ORANGE', 'ORANGERED', 'ORCHID', 'PALEGOLDENROD',
        'PALEGREEN', 'PALETURQUOISE', 'PALEVIOLETRED', 'PAPAYAWHIP',
        'PEACHPUFF', 'PERU', 'PINK', 'PLUM', 'POWDERBLUE', 'PURPLE',
        'REBECCAPURPLE', 'RED', 'ROSYBROWN', 'ROYALBLUE', 'SADDLEBROWN',
        'SALMON', 'SANDYBROWN', 'SEAGREEN', 'SEASHELL', 'SIENNA',
        'SILVER', 'SKYBLUE', 'SLATEBLUE', 'SLATEGRAY', 'SLATEGREY',
        'SNOW', 'SPRINGGREEN', 'STEELBLUE', 'TAN', 'TEAL', 'THISTLE',
        'TOMATO', 'TURQUOISE', 'VIOLET', 'WHEAT', 'WHITE',
        'WHITESMOKE', 'YELLOW', 'YELLOWGREEN',
        # Legacy GLE named colors
        'BAKERS_CHOCOLATE', 'BLUE_VIOLET', 'BRASS', 'BRIGHT_GOLD',
        'BRONZE', 'BRONZE_II', 'BROWN_WEB', 'CADET_BLUE',
        'COOL_COPPER', 'COPPER', 'CORN_FLOWER_BLUE', 'DARK_BROWN',
        'DARK_GREEN', 'DARK_GREEN_COPPER', 'DARK_OLIVE_GREEN',
        'DARK_ORCHID', 'DARK_PURPLE', 'DARK_SLATE_BLUE',
        'DARK_SLATE_GRAY', 'DARK_SLATE_GREY', 'DARK_TAN',
        'DARK_TURQUOISE', 'DARK_WOOD', 'DIM_GRAY', 'DIM_GREY',
        'DUSTY_ROSE', 'FELDSPAR', 'FOREST_GREEN', 'FOREST_GREEN_WEB',
        'GRAY_WEB', 'GREEN_COPPER', 'GREEN_YELLOW',
        'GREY1', 'GREY5', 'GREY10', 'GREY20', 'GREY30', 'GREY40',
        'GREY50', 'GREY60', 'GREY70', 'GREY80', 'GREY90',
        'GREY_WEB', 'HUNTER_GREEN', 'INDIAN_RED', 'LAWN_GREEN',
        'LIGHT_BLUE', 'LIGHT_GRAY', 'LIGHT_GREY', 'LIGHT_STEEL_BLUE',
        'LIGHT_WOOD', 'LIME_GREEN', 'MANDARIAN_ORANGE', 'MAROON_WEB',
        'MEDIUM_AQUAMARINE', 'MEDIUM_BLUE', 'MEDIUM_FOREST_GREEN',
        'MEDIUM_GOLDENROD', 'MEDIUM_ORCHID', 'MEDIUM_SEA_GREEN',
        'MEDIUM_SLATE_BLUE', 'MEDIUM_SPRING_GREEN', 'MEDIUM_TURQUOISE',
        'MEDIUM_VIOLET_RED', 'MEDIUM_WOOD', 'MIDNIGHT_BLUE',
        'NAVY_BLUE', 'NEON_BLUE', 'NEON_PINK', 'NEW_MIDNIGHT_BLUE',
        'NEW_TAN', 'OLD_GOLD', 'ORANGE_RED', 'ORANGE_WEB',
        'PALE_GREEN', 'PINK_WEB', 'QUARTZ', 'RICH_BLUE', 'SCARLET',
        'SEA_GREEN', 'SEMI_SWEET_CHOCOLATE', 'SILVER_WEB', 'SKY_BLUE',
        'SLATE_BLUE', 'SPICY_PINK', 'SPRING_GREEN', 'STEEL_BLUE',
        'SUMMER_SKY', 'TAN_COLOR', 'VERY_DARK_BROWN',
        'VERY_LIGHT_GRAY', 'VERY_LIGHT_GREY', 'VIOLET_RED',
        'VIOLET_WEB', 'YELLOW_GREEN',
    )

    fonts = (
        # generic fonts
        'rm', 'rmb', 'rmi', 'rmbi',
        'ss', 'ssb', 'ssi', 'ssbi',
        'tt', 'ttb', 'tti', 'ttbi',

        # GLE / plotter fonts
        'glemark',
        'plba', 'plcc', 'plcg', 'plci', 'plcr', 'plcs', 'pldr', 'plge', 'plgg',
        'plgi', 'plsa', 'plsg', 'plsr', 'plss', 'plsym1', 'plsym2', 'plti', 'pltr',

        # Computer Modern / TeX fonts
        'texcmb', 'texcmex', 'texcmitt', 'texcmmi', 'texcmr', 'texcmsl',
        'texcmss', 'texcmssb', 'texcmssi', 'texcmsy', 'texcmti', 'texcmtt',

        # PostScript fonts
        'psagb', 'psagbo', 'psagd', 'psagdo',
        'psbd', 'psbdi', 'psbl', 'psbli',
        'psc', 'pscb', 'pscbo', 'psco',
        'psh', 'pshb', 'pshbo', 'pshn', 'pshnb', 'pshnbo', 'pshno', 'psho',
        'psncsb', 'psncsbi', 'psncsi', 'psncsr',
        'pspb', 'pspbi', 'pspi', 'pspr',
        'pssym',
        'pstb', 'pstbi', 'psti', 'pstr',
        'pszcmi', 'pszd',

        # Cyrillic
        'arial8', 'arialbd8', 'arialbi8', 'ariali8',
        'cokoi8b', 'cokoi8bi', 'cokoi8i', 'cokoi8n',
        'times8', 'timesbd8', 'timesbi8', 'timesi8',
    )

    markers = (
        'circle', 'fcircle', 'square', 'fsquare', 'diamond', 'fdiamond',
        'triangle', 'ftriangle', 'triangled', 'ftriangled',
        'star', 'fstar', 'starr', 'fstarr',
        'cross', 'plus', 'pcross', 'dot',
    )

    block_types = (
        'box', 'clip', 'config', 'contour', 'curve', 'fit', 'fitz', 'graph', 'key',
        'length', 'letz', 'name', 'object', 'origin', 'path', 'rot', 'rotate', 'scale', 'shear',
        'surface', 'table', 'tex', 'texpreamble', 'text', 'tran', 'translate', 'until', 'x2axis',
        'xaxis', 'y2axis', 'yaxis'
    )

    tokens = {
    'root': [
        (r'\s+', Whitespace),

        # Comments
        (r'![^\n]*', Comment.Single),

        # Strings
        (r'"[^"\n]*"', String.Double),
        (r"'[^'\n]*'", String.Single),

        # BEGIN/END blocks
        (
            words(
                block_types,
                prefix=r'\b(begin|end)(\s+)',
                suffix=r'\b'
            ),
            bygroups(Keyword.Reserved, Whitespace, Name.Class)
        ),

        # Built-in functions
        include('functions'),

        # User-defined subroutine
        (
            r'\b(sub)(\s+)([A-Za-z_]\w*)',
            bygroups(Keyword.Reserved, Whitespace, Name.Function)
        ),
        # Primary GLE keywords
        include('keywords'),

        # Graph language
        include('graph_axis'),
        include('graph_keywords'),

        # Constants
        include('justifications'),
        include('colors'),
        include('fonts'),
        include('markers'),

        # Graph datasets
        (r'\bd(?:\d+|n)\b', Name.Variable.Instance),

        # Data columns: c1, c2, ...
        (r'\bc\d+\b', Name.Variable.Class),

        # Numbers
        (r'\d+(?:\.\d*)?[eE][+-]?\d+[@#]?', Number.Float),
        (r'(?:\d+\.\d*|\.\d+)[@#]?', Number.Float),
        (r'\d+[@#]?', Number.Integer),

        # Operators
        (r'<>|<=|>=|==|:=|\.=|<<|>>', Operator),
        (r'[-~+/\\*%=<>&^|?:!.]', Operator),

        # Punctuation
        (r'[\[\]{}(),;]', Punctuation),

        # User variables
        (r'[A-Za-z_]\w*\$?', Name.Variable),
    ],

    'functions': [
    (
        words(
            functions,
            prefix=r'\b',
            suffix=r'(?=\s*\()'
        ),
        Name.Builtin
    ),
    ],

    'keywords': [
        (
            words(
                keywords,
                prefix=r'\b',
                suffix=r'\b(?!\$)'
            ),
            Keyword.Reserved
        ),
    ],

    'fonts': [
        (
            words(
                fonts,
                prefix=r'\b',
                suffix=r'\b'
            ),
            Name.Constant
        ),
    ],
    'markers': [
        (
            words(
                markers,
                prefix=r'\b',
                suffix=r'\b'
            ),
            Name.Constant
        ),
    ],
    'graph_axis': [
        (
            r'\b(?:x2?|y2?)'
            r'(?:axis|labels|side|subticks|ticks|noticks|names|places|title)\b',
            Keyword.Reserved
        ),
    ],

    'graph_keywords': [
        (
            words(
                graph_keywords,
                prefix=r'\b',
                suffix=r'\b'
            ),
            Keyword.Reserved
        ),
    ],

    'justifications': [
        (
            words(
                justifications,
                prefix=r'\b',
                suffix=r'\b'
            ),
            Name.Constant
        ),
    ],

    'colors': [
        (
            words(
                colors,
                prefix=r'\b',
                suffix=r'\b'
            ),
            Name.Constant
        ),
    ]
    }