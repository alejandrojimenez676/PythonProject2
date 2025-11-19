# control/router_neighbor_controller.py

from dao.connection import get_conn_router
from dao.router_neighbor_dao import RouterNeighborDAO

class RouterNeighborController:
    def __init__(self):
        self.conn = get_conn_router()
        self.dao = RouterNeighborDAO(self.conn)

    def list(self):
        return self.dao.list_all()

    def list_by_router(self, id_router):
        return self.dao.list_by_router(id_router)

    def upsert(self, id_router, ip_neighbor, cost=1, state="active"):
        return self.dao.upsert(id_router, ip_neighbor, cost, state)

    def delete(self, id_neighbor):
        return self.dao.delete(id_neighbor)

    def delete_by_router(self, router_id: int):
        sql = "DELETE FROM router_neighbor WHERE id_router = %s"
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (router_id,))
