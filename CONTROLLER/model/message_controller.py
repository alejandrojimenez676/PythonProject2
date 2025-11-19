from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class MessageController:
    message_id: Optional[int]               # PK
    router_id: int                          # Router que envió el mensaje
    type: Optional[str]                     # Tipo de mensaje
    data: Optional[str]                     # Contenido
    datetime: Optional[datetime] = None     # Fecha del mensaje
