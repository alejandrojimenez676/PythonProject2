# control/calculate_route_control.py
from datetime import datetime
from model.calculate_route import CalculateRoute
from dao.connection import get_conn_router
from dao.calculate_route_dao import CalculateRouteDAO


class CalculateRouteControl:

    def __init__(self):
        # DAO estático que usa conexiones internas (no pasar conn)
        self.dao = CalculateRouteDAO

    def list(self):
        return self.dao.list_all()

    def get(self, route_id: int):
        return self.dao.get(route_id)

    # -----------------------------------------------------------
    #   CARGAR TOPOLOGÍA DESDE LA BD (routers + router_neighbor)
    # -----------------------------------------------------------
    def _load_graph(self):
        """
        Construye un grafo { ip_src: { ip_dst: cost, ... }, ... }
        Usamos la tabla router_neighbor y la tabla router para obtener la ip del origen.
        También agregamos la arista inversa por si no está registrada en ambas direcciones.
        """
        graph = {}

        sql_neighbors = """
        SELECT r.ip_address AS ip_src,
               rn.ip_neighbor AS ip_dst,
               rn.cost AS cost
        FROM router_neighbor rn
        JOIN router r ON r.id_router = rn.id_router
        WHERE rn.state = 'active'
        """

        with get_conn_router() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql_neighbors)
                rows = cur.fetchall()

        for row in rows:
            src = row["ip_src"]
            dst = row["ip_dst"]
            cost = int(row["cost"]) if row["cost"] is not None else 1

            # asegurar entrada
            graph.setdefault(src, {})
            graph.setdefault(dst, {})

            # agregar arista (src -> dst)
            # si ya existe, dejar el menor coste
            existing = graph[src].get(dst)
            if existing is None or cost < existing:
                graph[src][dst] = cost

            # agregar arista inversa (dst -> src) para hacer el grafo no dirigido
            # si la red es dirigida y tienes entradas en ambas direcciones, puedes quitar esto.
            existing_inv = graph[dst].get(src)
            if existing_inv is None or cost < existing_inv:
                graph[dst][src] = cost

        return graph

    # -----------------------------------------------------------
    #   ALGORITMO DIJKSTRA (usa heapq)
    # -----------------------------------------------------------
    def _dijkstra(self, graph, start, end):
        import heapq

        # priority queue: (acc_cost, node, path_list)
        pq = [(0, start, [])]
        visited = set()

        while pq:
            acc_cost, node, path = heapq.heappop(pq)

            if node in visited:
                continue

            visited.add(node)
            path = path + [node]

            if node == end:
                return acc_cost, path

            for neighbor, weight in graph.get(node, {}).items():
                if neighbor not in visited:
                    heapq.heappush(pq, (acc_cost + weight, neighbor, path))

        return None, None

    # -----------------------------------------------------------
    #   CALCULAR Y GUARDAR RUTA (usa la topología real)
    # -----------------------------------------------------------
    def calculate(self, origin: str, destination: str, controller_id: int):
        """
        origin, destination: IPs (ej. '10.0.1.1')
        controller_id: id del controlador que solicita la ruta
        """

        # build graph
        graph = self._load_graph()

        # sanity checks
        if origin not in graph:
            # tal vez origin existe como nodo aislado sin vecinos; asegurarlo
            graph.setdefault(origin, {})
        if destination not in graph:
            graph.setdefault(destination, {})

        total_cost, path = self._dijkstra(graph, origin, destination)

        if path is None:
            raise ValueError(f"No existe ruta entre {origin} y {destination}")

        hops = max(len(path) - 1, 0)

        # crear el objeto que tu DAO espera (sin path ni cost porque la tabla no los tiene)
        route = CalculateRoute(
            route_id=None,
            origin=origin,
            destination=destination,
            hops=hops,
            calculation_date=datetime.now(),
            controller_id=controller_id
        )

        # guardar en BD
        self.dao.create(route)

        # imprimir info útil al usuario
        print(f"Ruta calculada: {' -> '.join(path)} (coste total = {total_cost}, hops = {hops})")

        return route

    def delete(self, route_id: int):
        deleted = self.dao.delete(route_id)
        if not deleted:
            raise ValueError("Ruta no encontrada")
