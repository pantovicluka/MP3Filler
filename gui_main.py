import sys
from PyQt6 import QtWidgets

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QHBoxLayout,
    QLineEdit,
    QVBoxLayout,
    QWidget
)

import file_browser
from controller import Controller

class MainWindow(QMainWindow):
    def __init__(self, controller: Controller):
        super().__init__()
        self.controller = controller

        self.setWindowTitle("MP3Filler")
        self.setStyleSheet("background-color: rgb(211,211,211); color: black;")

        #File path part
        self.file_browser = file_browser.FileBrowser()
        self.file_browser.file_dropped.connect(self.handle_dropped_file)

        self.browse_button = QPushButton("Choose files...")
        self.browse_button.setStyleSheet("background-color: rgb(198,198,198);")
        self.browse_button.clicked.connect(self.open_file_dialog)

        self.path_panel = QHBoxLayout()
        self.path_panel.addWidget(self.file_browser)
        self.path_panel.addWidget(self.browse_button)

        #Song data part
        self.song_name_textbox = QLineEdit()
        self.song_name_textbox.setPlaceholderText("Enter the Song Name")
        self.song_name_textbox.setStyleSheet("background-color: white; color: black; border-color: black;")

        self.song_button = QPushButton("Enter")
        self.song_button.setStyleSheet("background-color: rgb(198,198,198);")
        self.song_button.clicked.connect(self.song_enter_pressed)

        self.song_panel = QHBoxLayout()
        self.song_panel.addWidget(self.song_name_textbox)
        self.song_panel.addWidget(self.song_button)

        layout = QVBoxLayout()
        layout.addLayout(self.path_panel)
        layout.addLayout(self.song_panel)

        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)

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
        self.file_browser.setText(path)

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