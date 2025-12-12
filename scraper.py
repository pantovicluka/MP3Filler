from dataclasses import dataclass
import requests

@dataclass
class SongInfo:
    title: str = "Unknown"
    artist: str = "Unknown"
    album: str = "Unknown"
    year: int = -1
    genre: str = "Unknown"
    track_number: int = -1
    disc_number: int = -1
    album_artist: str = "Unknown"
    cover_art: bytes | None = None

class Scraper:
    def __init__(self, song_name: str):
        self.song_data = SongInfo()
        self.song_name = song_name
        self.BASE_URL = "https://itunes.apple.com/search"

    def scrape(self) -> SongInfo | None:
        params = {"term" : self.song_name, "entity" : "song", "limit" : 1}
        response = requests.get(self.BASE_URL, params = params, timeout = 5)
        response.raise_for_status()

        data = response.json()
        if data.get("resultCount", 0) == 0:
            return None

        item = data["results"][0]

        title = item.get("trackName")
        artist = item.get("artistName")
        album = item.get("collectionName")
        genre = item.get("primaryGenreName")
        release_date = item.get("releaseDate")
        year = None
        if release_date and len(release_date) >= 4:
            try:
                year = int(release_date[:4])
            except ValueError:
                year = None

        track_number = item.get("trackNumber")
        disc_number = item.get("discNumber")
        cover_url = item.get("artworkUrl100")
        cover_art = requests.get(cover_url, timeout = 5).content

        self.song_data = SongInfo(title = title, artist = artist, album = album, track_number = track_number, year = year, genre = genre, disc_number = disc_number, cover_art = cover_art)
        return None