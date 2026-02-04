import sys
from pathlib import Path

from PyQt6 import QtWidgets, QtCore

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QHBoxLayout,
    QLineEdit,
    QVBoxLayout,
    QWidget, QLabel
)

import file_browser
from controller import Controller

class MainWindow(QMainWindow):
    def __init__(self, controller: Controller):
        super().__init__()
        self.controller = controller
        self.setWindowTitle("MP3Filler")
        self.setFixedWidth(400)
        self.setFixedHeight(350)

        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e1e; }
            QLabel { color: #ffffff; font-size: 14px; font-weight: bold; }
            QLineEdit { background-color: #2b2b2b; color: white; border: 1px solid #3d3d3d; border-radius: 5px; adding: 8px; }
            QPushButton { background-color: #007aff; color: white; border-radius: 5px; padding: 8px 15px; font-weight: bold; }
            QPushButton:hover { background-color: #0063cc; }
            background-color: rgb(211,211,211); color: black; """)

        #Main
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        #Header
        header = QLabel("MP3 Metadata Filler")
        header.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(header)

        #File Part
        self.file_label = QLabel("Step 1: Select File")
        self.file_label.setStyleSheet("font-size: 11px; color: #888;")

        self.file_browser = file_browser.FileBrowser()
        self.file_browser.file_dropped.connect(self.handle_dropped_file)

        self.browse_button = QPushButton("Choose file")
        self.browse_button.setFixedWidth(110)
        self.browse_button.clicked.connect(self.open_file_dialog)

        self.filepath_panel = QHBoxLayout()
        self.filepath_panel.addWidget(self.file_browser)
        self.filepath_panel.addWidget(self.browse_button)

        main_layout.addWidget(self.file_label)
        main_layout.addLayout(self.filepath_panel)

        #Song Part
        self.name_label = QLabel("Step 2: Song Name")
        self.name_label.setStyleSheet("font-size: 11px; color: #888;")
        self.song_name_textbox = QLineEdit()
        self.song_name_textbox.setPlaceholderText("e.g. Blinding Lights")

        main_layout.addWidget(self.name_label)
        main_layout.addWidget(self.song_name_textbox)

        self.run_button = QPushButton("Start")
        self.run_button.setFixedHeight(40)
        self.run_button.clicked.connect(self.song_enter_pressed)
        main_layout.addWidget(self.run_button)

        main_layout.addStretch()

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def handle_dropped_file(self, path : str) -> None:
        self.controller.set_file_path(path)
        self.file_browser.setText(path)

    def open_file_dialog(self) -> None:
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self,
            "Select an MP3 file",
            "",
            "MP3 Files (*.mp3)"
        )
        if not path:
            return

        self.handle_selected_file(path)

    def handle_selected_file(self, path : str) -> None:
        if not path.lower().endswith(".mp3"):
            QtWidgets.QMessageBox.warning(self, "Invalid file", "Please select an MP3 file.")
            return

        self.controller.set_file_path(path)
        self.file_browser.setText(Path(path).name)

    def song_enter_pressed(self) -> None:
        song_name_str = self.song_name_textbox.text()
        if not song_name_str:
            QtWidgets.QMessageBox.warning(self, "Missing song name", "Please enter the song name.")
            return

        self.controller.set_song_name(song_name_str)

        try:
            self.controller.run()
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Error", f"An error occurred:\n{e}")
            return

        QtWidgets.QMessageBox.information(self, "Done", "Tags written successfully.")

def main():
    app = QApplication(sys.argv)
    main_window = MainWindow(Controller())
    main_window.resize(800, 600)
    main_window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()