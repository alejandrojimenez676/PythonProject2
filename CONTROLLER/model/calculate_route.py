from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class CalculateRoute:
    route_id: Optional[int]                 # PK
    origin: str                             # IP origen
    destination: str                        # IP destino
    hops: Optional[int]                     # Cantidad de saltos
    calculation_date: Optional[datetime]    # Fecha de cálculo
    controller_id: Optional[int]            # FK hacia controller
