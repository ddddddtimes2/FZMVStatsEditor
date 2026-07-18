from PySide6 import QtGui
from PySide6.QtCore import Qt, QMargins, QSize
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import QProgressBar

from src.view.popover import PopoverButton, PopoverContent
from src.widgets.widgets import dddLabel, dddPalette, dddProgressBar, dddReverseProgressBar, dddHBoxLayout


class AppStyle:

    size                = QSize(1650, 1000)

    color1              = QColor.fromRgb(30, 31, 34)
    color2              = QColor.fromRgb(43, 45, 48)
    color_focused       = QColor.fromRgb(38, 40, 46)
    color_font          = QColor.fromRgb(255, 255, 255)
    color_font_disabled = QColor.fromRgb(85, 111, 111)
    color_detail        = QColor.fromRgb(132, 45, 195)

    font_header         = QFont(["Segoe UI", "Ubuntu"], pointSize=11, weight=QtGui.QFont.Weight.Bold)
    font_text           = QFont(["Segoe UI", "Ubuntu"], pointSize=10, weight=QtGui.QFont.Weight.Normal)
    font_code           = QFont(["Consolas", "Inconsolata"], pointSize=9)

    class PreviewPanel:
        width       = 400
        padding     = QMargins(5, 5, 5, 5)
        v_alignment = Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft

        class TitleLabel:
            size = QSize(182, 30)
            alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter

        class ValueLabel:
            size = QSize(100, 30)
            alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter

        class StatBar:
            size = QSize(100, 15)
            alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop

    class StatEditor:
            size           = (48, 25)
            margins        = QMargins(0, 1, 0, 1)
            text_alignment = Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
            bg_color       = QColor.fromRgb(30, 31, 34)

    def header_label(self, text: str):
        return dddLabel(
            text,
            font      = self.font_header,
            alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
            margins   = QMargins(0, 8, 0, 2)
        )

    def named_label(self, text: str, help_str: str = ""):
        if help_str == "":
            return dddLabel(
                text,
                font      = self.font_text,
                size      = self.PreviewPanel.TitleLabel.size,
                alignment = self.PreviewPanel.TitleLabel.alignment,
                palette   = dddPalette(font_color=self.color_font),
                margins   = QMargins(15, 0, 0, 0)
            )
        else:
            layout = dddHBoxLayout(
                layout = (
                    dddLabel(
                        text,
                        font      = self.font_text,
                        alignment = self.PreviewPanel.TitleLabel.alignment,
                        palette   = dddPalette(font_color=self.color_font),
                        margins   = QMargins(15, 0, 6, 0)
                    ),
                    PopoverButton(PopoverContent(help_str)),
                ),
            )
            layout.addStretch(1)
            return layout

    def value_label(self, text: str):
        return dddLabel(
            text,
            font      = self.font_text,
            size      = self.PreviewPanel.ValueLabel.size,
            alignment = self.PreviewPanel.ValueLabel.alignment,
            palette   = dddPalette(font_color=self.color_font_disabled),
            margins   = QMargins(0, 0, 0, 0)
        )

    def stat_bar(self, min, max, reverse: bool = False):
        if reverse:
            return dddReverseProgressBar(
                min,
                max,
                size         = self.PreviewPanel.StatBar.size,
                alignment    = self.PreviewPanel.StatBar.alignment,
                palette      = dddPalette(highlight_color=self.color_detail),
                text_visible = False,
            )
        else:
            return dddProgressBar(
                min,
                max,
                size         = self.PreviewPanel.StatBar.size,
                alignment    = self.PreviewPanel.StatBar.alignment,
                palette      = dddPalette(highlight_color=self.color_detail),
                text_visible = False
            )
