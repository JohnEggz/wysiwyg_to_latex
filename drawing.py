from PyQt6.QtCore import QPointF
from PyQt6.QtGui import QFont, QFontMetricsF
from data_types import Func_Division, Line, MyChar


def find_MyChar_dimentions(
    mychar: MyChar,
    font: QFont
) -> tuple[float, float, float]:
    # Initialize variables for the character's own metrics
    char_ascent = 0.0
    char_descent = 0.0
    char_length = 0.0

    # Initialize variables for superscript's metrics
    superscript_line_ascent = 0.0
    superscript_line_descent = 0.0
    superscript_line_length = 0.0

    # Initialize variables for subscript's metrics
    subscript_line_ascent = 0.0
    subscript_line_descent = 0.0
    subscript_line_length = 0.0

    # Get main character text and potential super/subscripts
    text = mychar.character
    superscript = mychar.superscript
    subscript = mychar.subscript

    # Get font metrics for the main character
    fm = QFontMetricsF(font)
    char_ascent = fm.ascent()
    char_descent = fm.descent()
    char_length = fm.horizontalAdvance(text) # Calculate actual char length

    # Calculate dimensions for superscript if it exists
    if isinstance(superscript, Line):
        superscript_line_ascent, \
        superscript_line_descent, \
        superscript_line_length = find_Line_dimmentions(superscript)

    # Calculate dimensions for subscript if it exists
    if isinstance(subscript, Line):
        subscript_line_ascent, \
        subscript_line_descent, \
        subscript_line_length = find_Line_dimmentions(subscript)

    max_ascent = char_ascent
    max_decent = char_descent

    max_length = char_length + max(superscript_line_length, subscript_line_length)

    if isinstance(superscript, Line):
        max_ascent = max(max_ascent, char_ascent + superscript_line_ascent)
        max_decent = max(max_decent, max(0.0, superscript_line_descent - char_ascent))

    if isinstance(subscript, Line):
        max_ascent = max(max_ascent, max(0.0, subscript_line_ascent - char_descent))
        max_decent = max(max_decent, char_descent + subscript_line_descent)

    return max_ascent, max_decent, max_length


# def find_Func_Division_dimentions(
#     division: Func_Division,
# ) -> tuple[float, float]:
#     pass
def find_Line_dimmentions(
    line: Line,
) -> tuple[float, float, float]:
    child = line.child
    font1 = QFont("Times New Roman", 20)
    if isinstance(child, MyChar):
        return find_MyChar_dimentions(child, font1)

class DrawMath:
    def __init__(self, line: Line) -> None:
        child = line.child
        font1 = QFont("Times New Roman", 40)
        if isinstance(child, MyChar):
            x = find_MyChar_dimentions(child, font1)
            print(x)
