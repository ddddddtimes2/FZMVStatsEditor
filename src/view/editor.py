from PySide6.QtCore import Qt, QSize, QMargins
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QWidget, QTableWidget, QVBoxLayout, QHBoxLayout, QLabel, QAbstractItemView, QFrame, \
    QStyle, QSpacerItem

from src.app.style import AppStyle
from src.data.f0mv.stat_block import StatBlockFieldMetadata
from src.view.accel_preview import AccelerationStatsPreviewPanel
from src.view.acceleration_graph import AccelerationGraph
from src.view.preview import StatsPreviewPanel
from src.view.rotated_header import RotatedHeaderView
from src.widgets.widgets import dddVBoxLayout, dddHBoxLayout, dddButton, dddLabel


class StatsEditorView(QWidget):

    custom_style = None

    loaded_rom_header    = None
    stats_table_editor   = None
    stat_block_preview   = None
    acceleration_preview = None
    acceleration_graph   = None
    buttons              = None

    def __init__(self, parent=None):
        super().__init__(parent)

        self.view_layout: dddVBoxLayout = None

        self.custom_style = AppStyle()

        self.loaded_rom_header:    QHBoxLayout                   = None
        self.loaded_rom_label:     QLabel                        = None
        self.stats_table_editor:   QTableWidget                  = None
        self.stat_block_preview:   StatsPreviewPanel             = None
        self.acceleration_preview: AccelerationStatsPreviewPanel = None
        self.acceleration_graph:   AccelerationGraph             = None

        self.buttons = {}

        self.fully_started: bool = False

        self._setup_layout_startup()

    def _setup_layout_startup(self):
        self.view_layout = QHBoxLayout()

        self._setup_rom_header()
        self.view_layout = dddVBoxLayout(layout=(
            self.loaded_rom_header,
        ))
        self.setLayout(self.view_layout)


    def _setup_layout(self, header_names: list[str], preview_fields: tuple[StatBlockFieldMetadata, ...]):
        self.view_layout = QHBoxLayout()

        self._setup_rom_header()
        self._setup_table_editor(header_names)
        self._setup_preview(preview_fields)
        self._setup_acceleration_graph()

        right_col = dddVBoxLayout(layout=(
            self.custom_style.header_label("STATS EDITOR"),
            self.stats_table_editor,
            self.custom_style.header_label("ACCELERATION"),
            self.acceleration_preview,
            self.acceleration_graph
        ))
        right_col.addStretch(1)

        self.view_layout = dddVBoxLayout(layout=(
            self.loaded_rom_header,
            dddHBoxLayout(layout=(
                self.stat_block_preview,
                right_col
            ))
        ))

        QWidget().setLayout(self.layout())
        self.setLayout(self.view_layout)

        self.fully_started = True

    def update_rom_name(self, name: str):
        self.loaded_rom_label.setText(name)

    def _setup_rom_header(self):
        self.buttons['load'] = dddButton(icon=self.style().standardIcon(QStyle.StandardPixmap.SP_DirOpenIcon),   size=QSize(20, 20))
        self.buttons['save'] = dddButton(icon=self.style().standardIcon(QStyle.StandardPixmap.SP_DirClosedIcon), size=QSize(20, 20))
        self.buttons['undo'] = dddButton(icon=self.style().standardIcon(QStyle.StandardPixmap.SP_ArrowBack),     size=QSize(20, 20))
        self.buttons['redo'] = dddButton(icon=self.style().standardIcon(QStyle.StandardPixmap.SP_ArrowForward),  size=QSize(20, 20))

        self.loaded_rom_label = dddLabel("", size=QSize(1000, 20), margins=QMargins(10, 0, 0, 0))

        self.loaded_rom_header = dddHBoxLayout(layout=(
            dddHBoxLayout(layout=(
                self.buttons['load'], self.buttons['save'], self.buttons['undo'], self.buttons['redo']
            )),

            dddLabel("Loaded ROM: ", margins=QMargins(20, 0, 0, 0)),
            self.loaded_rom_label
        ))

        self.buttons['load'].setEnabled(True)
        self.buttons['save'].setEnabled(False)
        self.buttons['undo'].setEnabled(False)
        self.buttons['redo'].setEnabled(False)

    def _setup_table_editor(self, header_names: list[str]):
        self.stats_table_editor = QTableWidget(10, 30)

        self.stats_table_editor.setFixedSize(1400, 400)
        self.stats_table_editor.setFrameShape(QFrame.Shape.NoFrame)
        self.stats_table_editor.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.stats_table_editor.setHorizontalHeader(RotatedHeaderView(Qt.Orientation.Horizontal, self.stats_table_editor))
        self.stats_table_editor.setHorizontalHeaderLabels(header_names)

    def _setup_preview(self, preview_fields: tuple[StatBlockFieldMetadata, ...]):
        self.stat_block_preview = StatsPreviewPanel(
            self.custom_style,
            preview_fields
        )
        self.acceleration_preview = AccelerationStatsPreviewPanel(self.custom_style)

    def _setup_acceleration_graph(self):
        self.acceleration_graph = AccelerationGraph()
