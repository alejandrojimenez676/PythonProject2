from dataclasses import dataclass
from typing import Optional, Literal
from datetime import datetime

# Estado posible del puerto (según tu ENUM en MySQL)
PortStatus = Literal['up', 'down']

@dataclass
class Port:
    port_id: Optional[int]            # PK
    id_router: int                    # FK hacia router.id_router
    port_number: int                  # Número del puerto físico
    port_name: Optional[str] = None   # Nombre del puerto (puede ser NULL)
    status: PortStatus = 'up'         # Estado (por defecto 'up')
    speed: Optional[str] = None       # Velocidad del puerto (puede ser NULL)
    last_update: Optional[datetime] = None  # Última actualización
