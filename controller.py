import data_writer
import scraper

class Controller:
    def __init__(self):
        self.file_path: str | None = None
        self.song_name: str | None = None

    def set_file_path(self, file_path):
        self.file_path = file_path

    def set_song_name(self, song_name):
        self.song_name = song_name

    def can_run(self) -> bool:
        return self.file_path is not None and self.song_name is not None

    def run(self):
        if self.can_run():
            s = scraper.Scraper(self.song_name)
            s.scrape()
            d = data_writer.DataWriter(self.file_path, s.song_data)
            d.write()
        else:
            raise RuntimeError("Missing key information")