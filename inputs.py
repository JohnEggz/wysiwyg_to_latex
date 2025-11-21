from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt6.QtGui import QPainter, QFont, QColor
from PyQt6.QtCore import Qt, QEvent, QSizeF

from data_types import Line
from drawing import DrawLine

class TextEditorWidget(QWidget):
    """
    A PyQt6 widget that serves as the main editable area.
    It handles keyboard input, updates the Line model, and triggers repaints.
    """
    def __init__(self, line: Line, parent=None):
        super().__init__(parent)
        self.line = line
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus) # Essential for receiving key events
        self.setWindowTitle("PyQt6 Simple Text Editor")
        self.setMinimumSize(600, 200) # Set an initial minimum window size

    def paintEvent(self, event):
        """
        Called when the widget needs to be repainted.
        It creates a QPainter and uses DrawLine to render the text.
        """
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing) # For smoother text

        # Draw a white background for the entire widget
        painter.fillRect(self.rect(), Qt.GlobalColor.white)

        # Use our DrawLine class to render the text
        drawer = DrawLine(painter, self.line)
        drawer.draw()

        painter.end() # Important to finalize painting operations

    def keyPressEvent(self, event):
        """
        Handles keyboard key press events.
        Adds characters to the line or removes them on Backspace.
        """
        if event.key() == Qt.Key.Key_Backspace:
            self.line.remove_last_char()
            self.update() # Request a repaint of the widget
        elif event.text() and event.text().isprintable():
            # Check if the key pressed is a printable character
            self.line.add_char(event.text())
            self.update() # Request a repaint
        else:
            # For any other key (e.g., modifier keys, arrow keys, etc.)
            # pass the event to the default handler.
            super().keyPressEvent(event)
