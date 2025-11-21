import sys
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QFont, QFontMetricsF, QColor
from PyQt6.QtCore import QPointF, Qt

class TextRectsExample(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 800, 400)
        self.setWindowTitle("Bounding Rectangles Example")

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # --- Example 1 ---
        font1 = QFont("Times New Roman", 40)
        font1.setItalic(True)
        painter.setFont(font1)
        fm1 = QFontMetricsF(font1)
        text1 = "Hello PyQt!"
        text_pos1 = QPointF(50, 100) # Baseline position

        # Draw the text
        painter.setPen(QColor(0, 0, 0)) # Black text
        painter.drawText(text_pos1, text1)

        # Calculate and draw boundingRect
        br1 = fm1.boundingRect(text1)
        br1_translated = br1.translated(text_pos1) # Move rect to text's baseline
        painter.setPen(QColor(255, 0, 0)) # Red outline
        painter.drawRect(br1_translated)

        # Calculate and draw tightBoundingRect
        tbr1 = fm1.tightBoundingRect(text1)
        tbr1_translated = tbr1.translated(text_pos1) # Move rect to text's baseline
        painter.setPen(QColor(0, 0, 255)) # Blue outline
        painter.drawRect(tbr1_translated)

        # Draw baseline for reference
        painter.setPen(QColor(0, 150, 0, 150)) # Transparent green
        painter.drawLine(0, int(text_pos1.y()), self.width(), int(text_pos1.y()))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = TextRectsExample()
    ex.show()
    sys.exit(app.exec())
