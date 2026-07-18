from PySide6.QtCore import Qt, QPoint, QSize
from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QPushButton, QStyle


class PopoverContent(QFrame):
    def __init__(self, text, parent=None):
        super().__init__(parent, Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint)
        self.setObjectName("Popover")
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setFrameShadow(QFrame.Shadow.Raised)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)

        self.label = QLabel(text)
        self.label.setWordWrap(True)
        layout.addWidget(self.label)

class PopoverButton(QPushButton):
    def __init__(self, popover: PopoverContent, parent=None):
        super().__init__(parent=parent)

        self.popover = popover

        self.setIcon(self.style().standardIcon(QStyle.StandardPixmap.SP_DialogHelpButton))
        self.setFlat(True)
        self.setFixedSize(18, 18)
        self.setIconSize(QSize(14, 14))
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.clicked.connect(self.show_popover)

    def show_popover(self):

        # Calculate position (spawn right below the question mark button)
        button_pos = self.mapToGlobal(QPoint(0, 0))
        popover_x = button_pos.x() - (self.popover.sizeHint().width() // 2) + (self.width() // 2)
        popover_y = button_pos.y() + self.height() + 5

        self.popover.move(popover_x, popover_y)
        self.popover.show()