import sys
from PyQt6.QtWidgets import QApplication

from data_types import Func_Division, Line, MyChar
from inputs import TextEditorWidget

def main():
    """
    Main function to initialize the PyQt6 application and display the editor.
    """
    app = QApplication(sys.argv)

    line = Line()

    a = MyChar(line, "a")
    b = MyChar(a, "b")
    a.child = b

    powah = Line()
    powah.add_char("2")
    b.superscript = powah

    c = MyChar(b, "c")

    myfun = Func_Division(c)
    myfun.numerator.add_char("e")
    myfun.denominator.add_char("f")

    # Create the main text editing widget and pass it our line model
    editor_widget = TextEditorWidget(line)
    editor_widget.show() # Display the widget

    sys.exit(app.exec()) # Start the Qt event loop

if __name__ == "__main__":
    main()
