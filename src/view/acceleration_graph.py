import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget
import pyqtgraph as pg


class AccelerationGraph(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFixedSize(800, 300)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.plot_widget = pg.PlotWidget(background='#1e1e1e00')
        layout.addWidget(self.plot_widget)

        # Disable user interactivity
        self.plot_widget.setMouseEnabled(x=False, y=False)
        self.plot_widget.setMenuEnabled(False)
        self.plot_widget.hideButtons()

        self.plot_widget.showGrid(x=True, y=True, alpha=0.15)
        label_style = {'color': '#a0a0a0', 'font-size': '12pt'}
        self.plot_widget.setLabel('left', 'Speed (km/h)', **label_style)
        self.plot_widget.setLabel('bottom', 'Time (s)', **label_style)

        axis_pen = pg.mkPen(color='#808080', width=1)
        self.plot_widget.getAxis('left').setPen(axis_pen)
        self.plot_widget.getAxis('bottom').setPen(axis_pen)
        self.plot_widget.getAxis('left').setTextPen(axis_pen)
        self.plot_widget.getAxis('bottom').setTextPen(axis_pen)

        time_data =  [0]
        speed_data = [0]

        line_pen = pg.mkPen(color='#ffff00', width=2.5)
        symbol_brush = pg.mkBrush(color='#ffff00')

        self.plot_item = self.plot_widget.plot(
            time_data,
            speed_data,
            pen=line_pen,
            symbol='o',
            symbolSize=6,
            symbolBrush=symbol_brush,
            symbolPen=line_pen
        )

        self.plot_widget.setXRange(0,  20, padding=0.02)
        self.plot_widget.setYRange(0, 500, padding=0.02)