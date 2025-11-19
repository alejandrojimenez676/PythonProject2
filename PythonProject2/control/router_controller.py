import ipaddress
from typing import Iterable
from model.router import Router
from dao.router_dao import RouterDAO

class RouterController:
    """Business rules + validation; orchestrates DAO"""

    def list(self):
        return RouterDAO.list_all()

    def get(self, id_router: int):
        return RouterDAO.get(id_router)

    def add(self, r: Router):
        self._validate(r)
        if RouterDAO.exists(r.id_router):
            raise ValueError(f"Router '{r.id_router}' already exists")
        RouterDAO.create(r)

    def update(self, r: Router):
        self._validate(r)
        if not RouterDAO.update(r):
            raise ValueError("Update failed (not found or no changes)")

    def delete(self, id_router: int):
        if not RouterDAO.delete(id_router):
            raise ValueError("Delete failed (not found)")

    def bulk_upsert(self, items: Iterable[Router]):
        for r in items:
            self._validate(r)
            RouterDAO.upsert(r)

    def _validate(self, r: Router):
        if not r.name:
            raise ValueError("Router name is required")
        if r.status not in ('ACTIVE', 'INACTIVE'):
            raise ValueError("status must be 'ACTIVO' or 'INACTIVE'")
        try:
            ipaddress.ip_address(r.ip_address)
        except Exception:
            raise ValueError("Invalid IP address format")
        if not (0 < r.port <= 65535):
            raise ValueError("Port must be between 1 and 65535")
