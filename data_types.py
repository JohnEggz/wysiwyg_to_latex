class MyChar:
    """
    Normal character
    """
    def __init__(
        self,
        parent: 'Line | MyChar | Func_Division',
        character: str,
    ):
        self.parent = parent
        self.child: 'MyChar | Func_Division | None' = None

        self.character = character
        self.superscript: Line | None = None
        self.subscript: Line | None = None
        self.overaccent: Line | None = None

    def destroy(self):
        """Removes itself"""
        self.parent.child = self.child

class Func_Division:
    """
    Division funciton
    """
    def __init__(
        self,
        parent: 'Line | MyChar | Func_Division',
    ):
        self.parent = parent
        self.child: 'MyChar | Func_Division | None' = None

        self.numerator = Line()
        self.denominator = Line()

    def destroy(self):
        """Removes itself"""
        self.parent.child = self.child

class Line:
    """
    Manages an antire line of characters
    """
    def __init__(
        self,
    ):
        self.parent: MyChar | Func_Division | None = None
        self.child: MyChar | Func_Division | None = None
        self.last_char: MyChar | Func_Division | Line = self

    def add_char(self, char_str: str):
        """Adds a new MyChar to the end of the line."""
        new_char = MyChar(self.last_char, char_str)
        self.last_char.child = new_char
        self.last_char = new_char # Update the last_char pointer

    def remove_last_char(self):
        """Removes the last MyChar from the line."""
        if self.last_char is self:
            return
        if self.last_char.parent is None:
            return

        parent_of_last = self.last_char.parent
        parent_of_last.child = None
        self.last_char = parent_of_last # Update the last_char pointer
