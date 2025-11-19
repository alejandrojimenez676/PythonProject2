from typing import List, Optional
from dao.connection import get_conn_controller
from model.calculate_route import CalculateRoute


class CalculateRouteDAO:
    TABLE = "calculate_route"

    @staticmethod
    def list_all() -> List[CalculateRoute]:
        sql = f"""
        SELECT route_id, origin, destination, hops,
               calculation_date, controller_id
        FROM {CalculateRouteDAO.TABLE}
        ORDER BY route_id
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql)
                return [CalculateRoute(**row) for row in cur.fetchall()]

    @staticmethod
    def get(route_id: int) -> Optional[CalculateRoute]:
        sql = f"""
        SELECT route_id, origin, destination, hops,
               calculation_date, controller_id
        FROM {CalculateRouteDAO.TABLE}
        WHERE route_id = %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (route_id,))
                row = cur.fetchone()
                return CalculateRoute(**row) if row else None

    @staticmethod
    def create(r: CalculateRoute):
        sql = f"""
        INSERT INTO {CalculateRouteDAO.TABLE}
        (origin, destination, hops, controller_id)
        VALUES (%s, %s, %s, %s)
        """
        params = (r.origin, r.destination, r.hops, r.controller_id)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    @staticmethod
    def delete(route_id: int) -> bool:
        sql = f"DELETE FROM {CalculateRouteDAO.TABLE} WHERE route_id=%s"
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (route_id,))
                return cur.rowcount > 0
