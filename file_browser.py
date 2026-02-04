from pathlib import Path
from PyQt6 import QtWidgets, QtCore

class FileBrowser(QtWidgets.QLabel):
    file_dropped = QtCore.pyqtSignal(str)

    def __init__(self, parent = None):
        super().__init__(parent)
        self._file_path = None

        self.setText("Drop MP3 File Here")
        self.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.setFixedHeight(100)
        self.setAcceptDrops(True)

        self.default_style = """
            QLabel {
                border: 2px dashed #444;
                border-radius: 10px;
                background-color: #252525;
                color: #888;
                font-size: 13px;
            }"""

        self.active_style = """
            QLabel {
                border: 2px dashed #007aff;
                background-color: #2a2a2a;
                color: #007aff;
            }"""

        self.setStyleSheet(self.default_style)

    @property
    def file_path(self):
        return self._file_path

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            url = event.mimeData().urls()[0].toLocalFile()
            if url.lower().endswith(".mp3"):
                self.setStyleSheet(self.active_style)
                event.acceptProposedAction()
                return

        event.ignore()

    def dragLeaveEvent(self, event):
        self.setStyleSheet(self.default_style)

    def dropEvent(self, event):
        self.setStyleSheet(self.default_style)
        path_str = event.mimeData().urls()[0].toLocalFile()

        if path_str.lower().endswith(".mp3"):
            self._file_path = path_str
            self.file_dropped.emit(path_str)
            display_name = Path(path_str).name
            self.setText(display_name)
            self.setStyleSheet(self.default_style)
            event.acceptProposedAction()