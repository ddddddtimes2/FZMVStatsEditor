from PySide6.QtCore import QSize, Qt, QMargins
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout

from src.app.style import AppStyle
from src.data.f0mv.stat_block import StatBlockFieldMetadata
from src.widgets.widgets import dddLabel, dddHBoxLayout, dddVBoxLayout


class StatsPreviewPanel(QWidget):

    def __init__(self, style: AppStyle, fields_to_show: tuple[StatBlockFieldMetadata, ...]):
        super().__init__()

        self.style = style

        self.setFixedWidth(self.style.PreviewPanel.width)

        self.labels = [style.value_label("") for _ in range(22)]

        self.stat_bars = (
            [
                style.stat_bar(400 * 4, 470 * 4),
            ] + [
                style.stat_bar(field.max_value, field.min_value, reverse=True) if field.lower_is_better
                else style.stat_bar(field.min_value, field.max_value)
                for field in fields_to_show[:2]
            ] + [
                style.stat_bar(520 * 4, 600 * 4),
            ] + [
                style.stat_bar(field.max_value, field.min_value, reverse=True) if field.lower_is_better
                else style.stat_bar(field.min_value, field.max_value)
                for field in fields_to_show[2:]
            ]
        )

        self.layout: dddVBoxLayout = dddVBoxLayout(
            alignment = Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft,
            spacing   = 0,
            layout = (

                dddHBoxLayout(layout=(style.named_label("Name"), self.labels[0])),

                style.header_label("SPEED"),
                dddHBoxLayout(layout=(
                    style.named_label(
                        "Speed",
                        help_str="Defined as a range between two km/h values. Speeds are stored in terms of quarters of a km/h (so divide the raw value by 4 to get km/h).\nWhen the machine reaches the maximum, it automatically decelerates until the minimum is reached. Then it accelerates again."
                    ),
                    self.labels[1], self.stat_bars[0]
                )),
                *(
                    dddHBoxLayout(layout=(
                        style.named_label(field.display_name, help_str=field.description),
                        self.labels[2+i], self.stat_bars[1+i]
                    ))
                    for i, field in enumerate(fields_to_show[0:2])
                ),

                style.header_label("BOOST"),
                dddHBoxLayout(layout=(
                    style.named_label(
                        "Boost speed",
                        help_str="Defined as a range between two km/h values. Speeds are stored in terms of quarters of a km/h (so divide the raw value by 4 to get km/h).\nMaximum and minimum speed of the machine when boosting. Works the same as normal speed."
                    ),
                    self.labels[4], self.stat_bars[3]
                )),
                *(
                    dddHBoxLayout(layout=(
                        style.named_label(field.display_name, help_str=field.description),
                        self.labels[5+i], self.stat_bars[4+i]
                    ))
                    for i, field in enumerate(fields_to_show[2:5])
                ),

                style.header_label("PHYSICAL"),
                *(
                    dddHBoxLayout(layout=(
                        style.named_label(field.display_name, help_str=field.description),
                        self.labels[8+i], self.stat_bars[7+i]
                    ))
                    for i, field in enumerate(fields_to_show[5:10])
                ),

                style.header_label("BRAKING"),
                *(
                    dddHBoxLayout(layout=(
                        style.named_label(field.display_name, help_str=field.description),
                        self.labels[13 + i], self.stat_bars[12 + i]
                    ))
                    for i, field in enumerate(fields_to_show[10:13])
                ),

                style.header_label("TURNING"),
                *(
                    dddHBoxLayout(layout=(
                        style.named_label(field.display_name, help_str=field.description),
                        self.labels[16+i], self.stat_bars[15+i]
                    ))
                    for i, field in enumerate(fields_to_show[13:])
                ),

            )
        )

        self.setLayout(self.layout)
