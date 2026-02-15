"""
Base Agent: Kelas dasar untuk semua intelligent agent.
======================================================
Menggunakan arsitektur BDI (Belief-Desire-Intention).
"""

import sys
import os
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import AgentStatus, RiskLevel
from utils.logger import MaritimoLogger


@dataclass
class Belief:
    """Representasi pengetahuan/persepsi agent tentang lingkungan."""
    key: str = ""
    value: Any = None
    confidence: float = 1.0   # 0-1
    timestamp: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


@dataclass
class Desire:
    """Tujuan yang ingin dicapai agent."""
    id: str = ""
    deskripsi: str = ""
    prioritas: int = 0        # 0 = terendah
    tercapai: bool = False


@dataclass
class Intention:
    """Rencana aksi yang dipilih agent."""
    id: str = ""
    aksi: str = ""
    parameter: Dict = field(default_factory=dict)
    status: str = "pending"    # pending, executing, completed, failed


class BaseAgent(ABC):
    """
    Base class untuk semua intelligent agent dalam sistem MSIAS.
    
    Mengimplementasikan arsitektur BDI:
    - Belief: Apa yang diketahui agent tentang lingkungan
    - Desire: Tujuan yang ingin dicapai
    - Intention: Rencana aksi yang dipilih
    """

    def __init__(self, nama: str, deskripsi: str):
        self.nama = nama
        self.deskripsi = deskripsi
        self.status = AgentStatus.AKTIF
        self.logger = MaritimoLogger(nama)

        # BDI Components
        self.beliefs: Dict[str, Belief] = {}
        self.desires: List[Desire] = []
        self.intentions: List[Intention] = []

        # Hasil analisis
        self.hasil_analisis: Dict[str, Any] = {}
        self.alerts: List[str] = []
        self.rekomendasi: List[str] = []

        # Inisialisasi desires default
        self._init_desires()

    @abstractmethod
    def _init_desires(self):
        """Inisialisasi tujuan-tujuan agent."""
        pass

    @abstractmethod
    def perceive(self, environment: Dict) -> None:
        """
        Perceive: Amati lingkungan dan update beliefs.
        
        Args:
            environment: Data lingkungan yang diamati.
        """
        pass

    @abstractmethod
    def deliberate(self) -> List[str]:
        """
        Deliberate: Evaluasi beliefs terhadap desires, tentukan intentions.
        
        Returns:
            List rekomendasi/aksi yang diperlukan.
        """
        pass

    @abstractmethod
    def act(self) -> Dict[str, Any]:
        """
        Act: Eksekusi intentions yang telah ditentukan.
        
        Returns:
            Hasil aksi agent berupa dictionary.
        """
        pass

    def update_belief(self, key: str, value: Any, confidence: float = 1.0):
        """Update pengetahuan agent."""
        self.beliefs[key] = Belief(key=key, value=value, confidence=confidence)

    def add_intention(self, id: str, aksi: str, parameter: Dict = None):
        """Tambahkan rencana aksi baru."""
        self.intentions.append(Intention(
            id=id, aksi=aksi,
            parameter=parameter or {},
            status="pending"
        ))

    def add_alert(self, pesan: str):
        """Tambahkan peringatan."""
        self.alerts.append(pesan)

    def add_rekomendasi(self, rekomendasi: str):
        """Tambahkan rekomendasi."""
        self.rekomendasi.append(rekomendasi)

    def get_risk_level(self, skor: float) -> RiskLevel:
        """Konversi skor ke risk level."""
        if skor <= 25:
            return RiskLevel.RENDAH
        elif skor <= 50:
            return RiskLevel.SEDANG
        elif skor <= 75:
            return RiskLevel.TINGGI
        else:
            return RiskLevel.KRITIS

    def reset(self):
        """Reset state agent untuk analisis baru."""
        self.alerts.clear()
        self.rekomendasi.clear()
        self.intentions.clear()
        self.hasil_analisis.clear()

    def run(self, environment: Dict) -> Dict[str, Any]:
        """
        Jalankan siklus lengkap agent: Perceive -> Deliberate -> Act.
        
        Args:
            environment: Data lingkungan saat ini.
            
        Returns:
            Hasil lengkap analisis agent.
        """
        self.reset()

        # 1. Perceive
        self.perceive(environment)

        # 2. Deliberate
        rekomendasi = self.deliberate()

        # 3. Act
        hasil = self.act()

        return {
            "agent": self.nama,
            "status": self.status.value,
            "beliefs": {k: {"value": v.value, "confidence": v.confidence}
                       for k, v in self.beliefs.items()},
            "alerts": self.alerts.copy(),
            "rekomendasi": rekomendasi,
            "hasil": hasil,
        }
