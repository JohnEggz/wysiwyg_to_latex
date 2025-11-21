
import sys

from PyQt6.QtWidgets import QApplication, QWidget
from data_types import Line, MyChar
from drawing import DrawMath


class TextRectsExample(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 800, 400)
        self.setWindowTitle("Bounding Rectangles Example")
        self.haha()

    def haha(self):

        line = Line()
        line.add_char("a")
        DrawMath(line)

        line = Line()
        supa = Line()
        suba = Line()
        line.add_char("a")
        line.child.superscript = supa
        supa.add_char("2")
        DrawMath(line)
        
        line = Line()
        supa = Line()
        suba = Line()
        line.add_char("a")
        line.child.superscript = supa
        supa.add_char("2")
        line.child.subscript = suba
        suba.add_char("balls")
        DrawMath(line)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = TextRectsExample()
    ex.show()
    sys.exit(app.exec())
