from functools import cached_property


class C:
    """The short summary.

    The extended summary,
    which may be multiple lines.

    Parameters
    ----------
    x:
        Uses signature type.
    y: int
        Uses manual type.

    """

    SOME_ATTRIBUTE: float
    """An attribute"""

    def __init__(self, x: str, y: int):
        self.x = x
        self.y = y
        self.z: int = 1
        """A documented init attribute"""

    def some_method(self):
        """A method"""

    @property
    def some_property(self):
        """A property"""

    @classmethod
    def some_class_method(cls):
        """A class method"""

    class D:
        """A nested class"""


class Child(C):
    def some_new_method(self):
        """A new method"""


class AttributesTable:
    """The short summary.

    Attributes
    ----------
    x:
        Uses signature type
    y: int
        Uses manual type
    z:
        Defined in init
    """

    x: str
    y: int
    """This docstring should not be used"""

    def __init__(self):
        self.z: float = 1


class AttributesAndProperties:
    """An example with explicit and discovered member documentation.

    Attributes:
        value (int): Explicit attribute description.
        manual (int): Explicit property description.
    """

    value: int
    undocumented: int

    @property
    def manual(self) -> int:
        """This property description should not replace the explicit one."""
        return 1

    @property
    def live(self) -> int:
        """Discovered property description."""
        return 2

    @cached_property
    def cached(self) -> int:
        """Discovered cached property description."""
        return 3
