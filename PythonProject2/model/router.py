from dataclasses import dataclass
from typing import Optional, Literal
from datetime import datetime

# Estado posible del router (según tu ENUM en MySQL)
RouterStatus = Literal['active', 'inactive']

@dataclass
class Router:
    id_router: Optional[int]          # PK, puede ser None si aún no está guardado en la BD
    name: str                         # Nombre del router
    ip_address: str                   # Dirección IP
    port: int                         # Puerto de conexión
    status: RouterStatus = 'active'   # Estado por defecto
    last_update: Optional[datetime] = None  # Fecha/hora de última actualización


