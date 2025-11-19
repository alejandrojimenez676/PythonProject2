from typing import List, Optional
from dao.connection import get_conn_router
from model.port import Port

class PortDAO:
    TABLE = 'port'

    @staticmethod
    def list_all(limit: int = 10000, offset: int = 0) -> List[Port]:
        sql = f"SELECT port_id, id_router, port_number, port_name, status, speed, last_update FROM {PortDAO.TABLE} ORDER BY port_id LIMIT %s OFFSET %s"
        with get_conn_router() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (limit, offset))
                return [Port(**row) for row in cur.fetchall()]

    @staticmethod
    def get(port_id: int) -> Optional[Port]:
        sql = f"SELECT port_id, id_router, port_number, port_name, status, speed, last_update FROM {PortDAO.TABLE} WHERE port_id = %s"
        with get_conn_router() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (port_id,))
                row = cur.fetchone()
                return Port(**row) if row else None

    @staticmethod
    def create(port: Port) -> None:
        sql = f"INSERT INTO {PortDAO.TABLE} (id_router, port_number, port_name, status, speed) VALUES (%s, %s, %s, %s, %s)"
        params = (port.id_router, port.port_number, port.port_name, port.status, port.speed)
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    @staticmethod
    def update(port: Port) -> bool:
        sql = f"UPDATE {PortDAO.TABLE} SET id_router=%s, port_number=%s, port_name=%s, status=%s, speed=%s WHERE port_id=%s"
        params = (port.id_router, port.port_number, port.port_name, port.status, port.speed, port.port_id)
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)
                return cur.rowcount > 0

    @staticmethod
    def delete(port_id: int) -> bool:
        sql = f"DELETE FROM {PortDAO.TABLE} WHERE port_id=%s"
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (port_id,))
                return cur.rowcount > 0
