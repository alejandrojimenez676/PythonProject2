from typing import List, Optional
from dao.connection import get_conn_controller
from model.controller import Controller


class ControllerDAO:
    TABLE = "controller"

    @staticmethod
    def list_all(limit: int = 1000, offset: int = 0) -> List[Controller]:
        sql = f"""
        SELECT controller_id, name, ip_address, algorithm, version, last_update
        FROM {ControllerDAO.TABLE}
        ORDER BY controller_id
        LIMIT %s OFFSET %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (limit, offset))
                return [Controller(**r) for r in cur.fetchall()]

    @staticmethod
    def get(controller_id: int) -> Optional[Controller]:
        sql = f"""
        SELECT controller_id, name, ip_address, algorithm, version, last_update
        FROM {ControllerDAO.TABLE}
        WHERE controller_id = %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (controller_id,))
                row = cur.fetchone()
                return Controller(**row) if row else None

    @staticmethod
    def create(ctrl: Controller) -> None:
        sql = f"""
        INSERT INTO {ControllerDAO.TABLE}
        (name, ip_address, algorithm, version)
        VALUES (%s, %s, %s, %s)
        """
        params = (ctrl.name, ctrl.ip_address, ctrl.algorithm, ctrl.version)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    @staticmethod
    def update(ctrl: Controller) -> bool:
        sql = f"""
        UPDATE {ControllerDAO.TABLE}
        SET name=%s, ip_address=%s, algorithm=%s, version=%s
        WHERE controller_id=%s
        """
        params = (ctrl.name, ctrl.ip_address, ctrl.algorithm,
                  ctrl.version, ctrl.controller_id)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)
                return cur.rowcount > 0

    @staticmethod
    def delete(controller_id: int) -> bool:
        sql = f"DELETE FROM {ControllerDAO.TABLE} WHERE controller_id=%s"
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (controller_id,))
                return cur.rowcount > 0
