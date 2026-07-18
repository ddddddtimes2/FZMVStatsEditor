from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QWidget, QVBoxLayout, QMainWindow, QMessageBox, QFileDialog

from src.app.style import AppStyle
from src.controller.controller import StatEditionController
from src.model.model import F0MVStatBlockDataModel
from src.view.editor import StatsEditorView


class App(QMainWindow):

    view:       StatsEditorView
    controller: StatEditionController
    model:      F0MVStatBlockDataModel


    def __init__(self):
        super().__init__()

        self._setup_window()
        self._setup_model()
        self._setup_view()
        self._setup_controller()
        self._setup_menu_bar()

        # self._DEBUG_initialize()


    # ===== WINDOW SETUP

    def _setup_window(self):
        self.setMinimumSize(AppStyle.size)
        self.setWindowTitle("F0MV Stats Editor")


    # ===== MENU BAR AND ACTIONS

    def _setup_menu_bar(self):
        self.menu_bar = self.menuBar()

        file_menu = self.menu_bar.addMenu("&File")
        self._setup_load_action(file_menu)
        self._setup_save_action(file_menu)

        edit_menu = self.menu_bar.addMenu("&Edit")
        self._setup_undo_action(edit_menu)
        self._setup_redo_action(edit_menu)


        help_menu = self.menu_bar.addMenu("&Help")
        self._setup_about(help_menu)

    def _setup_load_action(self, file_menu):
        load_action = QAction("&Load ROM", self)
        load_action.triggered.connect(self.controller._show_file_dialog)
        load_action.setShortcut("Ctrl+O")
        file_menu.addAction(load_action)

    def _setup_save_action(self, file_menu):
        self._save_action = QAction("&Save ROM", self)
        self._save_action.triggered.connect(self.controller._write_to_file)
        self._save_action.setShortcut("Ctrl+S")
        self._save_action.setEnabled(False)
        file_menu.addAction(self._save_action)

    def _setup_undo_action(self, edit_menu):
        self._undo_action = QAction("&Undo", self)
        self._undo_action.triggered.connect(self.controller.undo)
        self._undo_action.setShortcut("Ctrl+Z")
        self._undo_action.setEnabled(False)
        edit_menu.addAction(self._undo_action)

    def _setup_redo_action(self, edit_menu):
        self._redo_action = QAction("&Redo", self)
        self._redo_action.triggered.connect(self.controller.redo)
        self._redo_action.setShortcut("Ctrl+Y")
        self._redo_action.setEnabled(False)
        edit_menu.addAction(self._redo_action)

    def enable_saving(self):
        self._save_action.setEnabled(True)

    def set_enable_undo(self, value: bool):
        self._undo_action.setEnabled(value)

    def set_enable_redo(self, value: bool):
        self._redo_action.setEnabled(value)


    def _setup_about(self, help_menu):
        def show_about():
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("About This App")
            msg_box.setText("FZMV Stats Editor v0.1.0 by dddddddddddd\nA stat block editor for F-Zero: Maximum Velocity (U).")
            msg_box.setIcon(QMessageBox.Icon.Information)

            msg_box.setWindowFlags(msg_box.windowFlags() | Qt.WindowType.CustomizeWindowHint)
            msg_box.setWindowFlag(Qt.WindowType.WindowMaximizeButtonHint, False)

            msg_box.setStyleSheet("QLabel{ min-width: 250px; min-height: 120px; }")

            msg_box.exec()

        about_action = QAction("&About...", self)
        about_action.triggered.connect(show_about)
        about_action.setShortcut("F1")
        help_menu.addAction(about_action)


    # ===== SETUP MVC COMPONENTS

    def _setup_view(self):
        self.view = StatsEditorView()
        self.setCentralWidget(self.view)

    def _setup_model(self):
        self.model = F0MVStatBlockDataModel()

    def _setup_controller(self):
        self.controller = StatEditionController(self, self.view, self.model)

    def _DEBUG_initialize(self):
        self.controller.update_rom('/home/adri/Desktop/personal/games/decomp-ff4/fzmv/original.gba')
