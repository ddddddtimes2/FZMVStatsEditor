from PySide6.QtWidgets import QWidget

from src.app.style import AppStyle
from src.widgets.widgets import dddHBoxLayout, dddVBoxLayout


class AccelerationStatsPreviewPanel(QWidget):

    def __init__(self, style: AppStyle):
        super().__init__()

        self.style = style

        self.setFixedWidth(600)

        self.labels = [style.value_label("") for _ in range(7)]
        self.layout: dddHBoxLayout = dddHBoxLayout(
            layout = (
                dddVBoxLayout(layout=(
                    dddHBoxLayout(layout=(style.named_label("Accelerations"), self.labels[0])),
                    dddHBoxLayout(layout=(style.named_label(""), self.labels[1])),
                    dddHBoxLayout(layout=(style.named_label(""), self.labels[2])),
                    dddHBoxLayout(layout=(style.named_label(""), self.labels[3])),
                )),
                dddVBoxLayout(layout=(
                    dddHBoxLayout(layout=(style.named_label("Thresholds"), self.labels[4])),
                    dddHBoxLayout(layout=(style.named_label(""), self.labels[5])),
                    dddHBoxLayout(layout=(style.named_label(""), self.labels[6])),
                )),
            )
        )

        self.setLayout(self.layout)