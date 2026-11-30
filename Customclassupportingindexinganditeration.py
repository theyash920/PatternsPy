#Python calls special methods behind the scenes. obj[i] calls __getitem__, len(obj) calls __len__, and a for loop calls __iter__ to get an iterator, then calls __next__ repeatedly until it raises StopIteration. So I implement those methods on my class. I can write __iter__ as a generator with yield to avoid writing a separate iterator class.

class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, i):
        return self._songs[i]

    def __iter__(self):
        for s in self._songs:
            yield s