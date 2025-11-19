from model.port import Port
from dao.port_dao import PortDAO

class PortController:
    """Business rules + validation; orchestrates DAO"""

    @staticmethod
    def list():
        return PortDAO.list_all()

    @staticmethod
    def get(port_id: int):
        return PortDAO.get(port_id)

    @staticmethod
    def add(p: Port):
        PortController._validate(p)
        PortDAO.create(p)

    @staticmethod
    def update(p: Port):
        PortController._validate(p)
        if not PortDAO.update(p):
            raise ValueError("Update failed (not found or no changes)")

    @staticmethod
    def delete(port_id: int):
        if not PortDAO.delete(port_id):
            raise ValueError("Delete failed (not found)")

    @staticmethod
    def _validate(p: Port):
        if not (0 < p.port_number <= 65535):
            raise ValueError("Invalid port number (must be 1–65535)")
        if p.status not in ('up', 'down'):
            raise ValueError("Status must be 'up' or 'down'")
        if p.speed and not p.speed.replace('Gbps', '').replace('Mbps', '').isdigit():
            raise ValueError("Invalid speed format (e.g., '1Gbps', '100Mbps')")
