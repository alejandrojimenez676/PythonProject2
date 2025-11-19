from typing import List, Optional
from dao.connection import get_conn_controller
from model.router_control import RouterControl


class RouterControlDAO:
    TABLE = "router_control"

    @staticmethod
    def list_all() -> List[RouterControl]:
        sql = f"""
        SELECT router_id, ip_address, cost, state,
               last_communication, controller_id
        FROM {RouterControlDAO.TABLE}
        ORDER BY router_id
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql)
                return [RouterControl(**row) for row in cur.fetchall()]

    @staticmethod
    def get(router_id: int) -> Optional[RouterControl]:
        sql = f"""
        SELECT router_id, ip_address, cost, state,
               last_communication, controller_id
        FROM {RouterControlDAO.TABLE}
        WHERE router_id = %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (router_id,))
                row = cur.fetchone()
                return RouterControl(**row) if row else None

    @staticmethod
    def create(rc: RouterControl):
        sql = f"""
        INSERT INTO {RouterControlDAO.TABLE}
        (ip_address, cost, state, controller_id)
        VALUES (%s, %s, %s, %s)
        """
        params = (rc.ip_address, rc.cost, rc.state, rc.controller_id)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    @staticmethod
    def update(rc: RouterControl) -> bool:
        sql = f"""
        UPDATE {RouterControlDAO.TABLE}
        SET ip_address=%s, cost=%s, state=%s, controller_id=%s
        WHERE router_id=%s
        """
        params = (rc.ip_address, rc.cost, rc.state,
                  rc.controller_id, rc.router_id)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)
                return cur.rowcount > 0

    @staticmethod
    def delete(router_id: int) -> bool:
        sql = f"DELETE FROM {RouterControlDAO.TABLE} WHERE router_id=%s"
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (router_id,))
                return cur.rowcount > 0
