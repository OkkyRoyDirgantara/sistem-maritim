"""
Logger utilitas untuk sistem MSIAS.
"""

import logging
from datetime import datetime
from typing import Optional


class MaritimoLogger:
    """Custom logger untuk Maritime Safety Intelligent Agent System."""

    def __init__(self, nama_modul: str):
        self.nama_modul = nama_modul
        self.logger = logging.getLogger(nama_modul)
        self.logger.setLevel(logging.DEBUG)
        self._logs: list[dict] = []

    def info(self, pesan: str) -> str:
        entry = self._buat_entry("INFO", pesan)
        self._logs.append(entry)
        return f"[{entry['waktu']}] [{self.nama_modul}] INFO: {pesan}"

    def warning(self, pesan: str) -> str:
        entry = self._buat_entry("WARNING", pesan)
        self._logs.append(entry)
        return f"[{entry['waktu']}] [{self.nama_modul}] ⚠ WARNING: {pesan}"

    def error(self, pesan: str) -> str:
        entry = self._buat_entry("ERROR", pesan)
        self._logs.append(entry)
        return f"[{entry['waktu']}] [{self.nama_modul}] ❌ ERROR: {pesan}"

    def critical(self, pesan: str) -> str:
        entry = self._buat_entry("CRITICAL", pesan)
        self._logs.append(entry)
        return f"[{entry['waktu']}] [{self.nama_modul}] 🚨 CRITICAL: {pesan}"

    def alert(self, pesan: str) -> str:
        entry = self._buat_entry("ALERT", pesan)
        self._logs.append(entry)
        return f"[{entry['waktu']}] [{self.nama_modul}] 🔔 ALERT: {pesan}"

    def _buat_entry(self, level: str, pesan: str) -> dict:
        return {
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "modul": self.nama_modul,
            "level": level,
            "pesan": pesan,
        }

    def get_logs(self, level: Optional[str] = None) -> list[dict]:
        if level:
            return [log for log in self._logs if log["level"] == level]
        return self._logs.copy()
