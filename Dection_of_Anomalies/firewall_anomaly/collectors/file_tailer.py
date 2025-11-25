import os
import time
from typing import Iterator, Optional


class FileTailer:
    def __init__(self, path: str, poll_interval: float = 0.5):
        self.path = path
        self.poll_interval = poll_interval
        self._fh: Optional[object] = None
        self._pos: int = 0

    def _open(self) -> None:
        if self._fh:
            return
        self._fh = open(self.path, "r", encoding="utf-8", errors="ignore")
        self._fh.seek(0, os.SEEK_END)
        self._pos = self._fh.tell()

    def _reopen_if_rotated(self) -> None:
        if not self._fh:
            return
        try:
            current_size = os.path.getsize(self.path)
        except OSError:
            time.sleep(self.poll_interval)
            return
        if current_size < self._pos:
            self._fh.close()
            self._fh = open(self.path, "r", encoding="utf-8", errors="ignore")
            self._pos = 0

    def stream(self) -> Iterator[str]:
        self._open()
        while True:
            self._reopen_if_rotated()
            if not self._fh:
                time.sleep(self.poll_interval)
                continue
            line = self._fh.readline()
            if not line:
                time.sleep(self.poll_interval)
                continue
            self._pos = self._fh.tell()
            yield line.rstrip("\n")