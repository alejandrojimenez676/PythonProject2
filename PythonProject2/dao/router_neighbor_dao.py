# dao/router_neighbor_dao.py

from model.router_neighbor import RouterNeighbor

class RouterNeighborDAO:
    def __init__(self, connection):
        self.connection = connection

    def list_all(self):
        cur = self.connection.cursor(dictionary=True)
        cur.execute("SELECT * FROM router_neighbor")
        rows = cur.fetchall()
        return [RouterNeighbor(**row) for row in rows]

    def list_by_router(self, id_router):
        cur = self.connection.cursor(dictionary=True)
        cur.execute("SELECT * FROM router_neighbor WHERE id_router=%s", (id_router,))
        rows = cur.fetchall()
        return [RouterNeighbor(**row) for row in rows]

    def upsert(self, id_router, ip_neighbor, cost, state):
        """
        Insertar si no existe, actualizar si ya existe.
        Requiere un índice único en (id_router, ip_neighbor).
        """
        cur = self.connection.cursor()

        sql = """
        INSERT INTO router_neighbor (id_router, ip_neighbor, cost, state)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            cost = VALUES(cost),
            state = VALUES(state),
            last_communication = CURRENT_TIMESTAMP
        """
        cur.execute(sql, (id_router, ip_neighbor, cost, state))
        self.connection.commit()
        return True

    def delete(self, id_neighbor):
        cur = self.connection.cursor()
        cur.execute("DELETE FROM router_neighbor WHERE id_neighbor = %s", (id_neighbor,))
        self.connection.commit()
        return cur.rowcount > 0

