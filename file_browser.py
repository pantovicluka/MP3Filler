from pathlib import Path
from PyQt6 import QtWidgets, QtCore

class FileBrowser(QtWidgets.QLabel):
    file_dropped = QtCore.pyqtSignal(str)

    def __init__(self, parent = None):
        super().__init__(parent)

        self._file_path = None

        self.setText("Drop files here or browse using the button below")
        self.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.setStyleSheet("QLabel { border: 2px solid black; border-radius: 0px; padding: 15px; color: black; font-size: 15px; }")
        self.setAcceptDrops(True)

    @property
    def file_path(self):
        return self._file_path

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        if not event.mimeData().hasUrls():
            event.ignore()
            return

        if self.file_path is not None:
            event.ignore()
            return

        path_str = event.mimeData().urls()[0].toLocalFile()
        path = Path(path_str)

        if path.exists() and path_str[-4:] == ".mp3":
            event.acceptProposedAction()
            self._file_path = path_str
            self.file_dropped.emit(path_str)
            self.setText(path_str)
        else:
            event.ignore()