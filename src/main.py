import sys

from PySide6.QtWidgets import QApplication

from src.app.app import App

if __name__ == "__main__":

    app = QApplication(sys.argv)
    form = App()
    form.show()

    sys.exit(app.exec())
