from PySide6.QtCore import QSize, Qt, QMargins
from PySide6.QtGui import QFont, QPalette, QColor, QIcon
from PySide6.QtWidgets import QLabel, QHBoxLayout, QLayout, QWidget, QVBoxLayout, QProgressBar, QPushButton


class dddLabel(QLabel):

    def __init__(
            self,
            text: str,
            /,
            size: QSize = None,
            alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
            font: QFont = None,
            palette: QPalette = None,
            margins: QMargins = None,
         ):

        super().__init__(text)

        self.setAlignment(alignment)
        if size    is not None: self.setFixedSize(size)
        if font    is not None: self.setFont(font)
        if palette is not None: self.setPalette(palette)
        if margins is not None: self.setContentsMargins(margins)


class dddProgressBar(QProgressBar):

    def __init__(
            self,
            minimum: int = 0,
            maximum: int = 100,
            value: int = None,
            /,
            size: QSize = None,
            margin: QMargins = None,
            palette: QPalette = None,
            alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
            text_visible: bool = True,
            parent = None
    ):

        super().__init__(parent)

        self.setMinimum(minimum)
        self.setMaximum(maximum)
        self.setValue(self.minimum() if value is None else value)

        self.setTextVisible(text_visible)

        if size      is not None: self.setFixedSize(size)
        if margin    is not None: self.setContentsMargins(margin)
        if palette   is not None: self.setPalette(palette)
        if alignment is not None: self.setAlignment(alignment)

    def setValue(self, value, /):
        super().setValue(min(max(value, self.minimum()), self.maximum()))

class dddReverseProgressBar(dddProgressBar):

    def __init__(
            self,
            minimum: int = 100,
            maximum: int = 0,
            value: int = None,
            /,
            size: QSize = None,
            margin: QMargins = None,
            palette: QPalette = None,
            alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
            text_visible: bool = True,
            parent = None
    ):
        super().__init__(
            -minimum, -maximum, None if value is None else -value, size, margin, palette, alignment, text_visible, parent
        )

    def setValue(self, value, /):
        super().setValue(-value)


class dddButton(QPushButton):
    def __init__(
            self,
            /,
            text: str = None,
            icon: QIcon = None,
            size: QSize = None,
    ):
        super().__init__()

        if text is not None: self.setText(text)
        if icon is not None: self.setIcon(icon)
        if size is not None: self.setFixedSize(size)


class dddVBoxLayout(QVBoxLayout):
    def __init__(
            self,
            /,
            parent = None,
            alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignTop,
            layout: tuple[QLayout | QWidget, ...] = tuple(),
            spacing: int = 0,
            margins: QMargins = None,
    ):
        super().__init__(parent)

        self.setAlignment(alignment)

        for elem in layout:
            if isinstance(elem, QLayout):
                self.addLayout(elem)
            elif isinstance(elem, QWidget):
                self.addWidget(elem)

        if margins is not None: self.setContentsMargins(margins)
        if spacing is not None: self.setSpacing(spacing)

class dddHBoxLayout(QHBoxLayout):

    def __init__(
            self,
            /,
            parent = None,
            alignment: Qt.AlignmentFlag = Qt.AlignmentFlag.AlignLeft,
            layout: tuple[QLayout | QWidget, ...] = tuple(),
            spacing: int = 0,
            margins: QMargins = None,
    ):
        super().__init__(parent)

        self.setAlignment(alignment)

        for elem in layout:
            if isinstance(elem, QLayout):
                self.addLayout(elem)
            elif isinstance(elem, QWidget):
                self.addWidget(elem)

        if margins is not None: self.setContentsMargins(margins)
        if spacing is not None: self.setSpacing(spacing)

class dddPalette(QPalette):

    def __init__(
            self,
            /,
            base_color: QColor = None,
            highlight_color: QColor = None,
            font_color: QColor = None,
    ):
        super().__init__()

        if base_color      is not None: self.setColor(self.ColorRole.Base,      base_color)
        if highlight_color is not None: self.setColor(self.ColorRole.Highlight, highlight_color)
        if font_color      is not None: self.setColor(self.ColorRole.Text,      font_color)