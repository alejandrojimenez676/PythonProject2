from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Controller:
    controller_id: Optional[int]            # PK
    name: str                               # Nombre del controlador
    ip_address: Optional[str]               # IP del controlador
    algorithm: Optional[str]                # Algoritmo (ej: Dijkstra)
    version: str = "1.3"                    # Versión por defecto
    last_update: Optional[datetime] = None  # Última actualización
