from mutagen.id3 import ID3, TIT2, TPE1, TALB, TDRC, TCON, TRCK, TPOS, TPE2, APIC
from scraper import SongInfo

class DataWriter:
    def __init__(self, file_name, song_info : SongInfo):
        self.song_info = song_info
        self.file_name = file_name

    def write(self):
        try:
            audio = ID3(self.file_name)
        except Exception as e:
            audio = ID3()
            print(e)

        audio.setall("TIT2", [TIT2(encoding=3, text=self.song_info.title)])
        audio.setall("TPE1", [TPE1(encoding=3, text=self.song_info.artist)])
        audio.setall("TALB", [TALB(encoding=3, text=self.song_info.album)])
        audio.setall("TDRC", [TDRC(encoding=3, text=str(self.song_info.year))])
        audio.setall("TCON", [TCON(encoding=3, text=self.song_info.genre)])
        audio.setall("TRCK", [TRCK(encoding=3, text=str(self.song_info.track_number))])
        audio.setall("TPOS", [TPOS(encoding=3, text=str(self.song_info.disc_number))])
        audio.setall("TPE2", [TPE2(encoding=3, text=self.song_info.album_artist)])
        #audio.delall("APIC")
        audio.add(APIC(encoding = 3, mime="image/jpeg", type=3, desc="Album Cover", data=self.song_info.cover_art))
        #os.rename(self.file_name, f"{self.song_info.title}.mp3")

        audio.save(self.file_name)