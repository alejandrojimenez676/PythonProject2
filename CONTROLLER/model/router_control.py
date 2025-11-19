from dataclasses import dataclass
from typing import Optional, Literal
from datetime import datetime

RouterControlState = Literal['active', 'inactive']

@dataclass
class RouterControl:
    router_id: Optional[int]                       # PK
    ip_address: Optional[str]                      # IP del router
    cost: Optional[int]                            # Costo del enlace
    state: RouterControlState = "active"           # Estado
    last_communication: Optional[datetime] = None  # Última comunicación
    controller_id: Optional[int] = None            # FK hacia controller
