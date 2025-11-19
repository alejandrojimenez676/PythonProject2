from dataclasses import dataclass


@dataclass
class RouterNeighbor:
    def __init__(
        self,
        id_neighbor=None,
        id_router=None,
        ip_neighbor=None,
        cost=None,
        state="active",
        last_communication=None
    ):
        self.id_neighbor = id_neighbor
        self.id_router = id_router
        self.ip_neighbor = ip_neighbor
        self.cost = cost
        self.state = state
        self.last_communication = last_communication

    def __repr__(self):
        return (
            f"RouterNeighbor(id_neighbor={self.id_neighbor}, "
            f"id_router={self.id_router}, "
            f"ip_neighbor='{self.ip_neighbor}', "
            f"cost={self.cost}, "
            f"state='{self.state}', "
            f"last_communication='{self.last_communication}')"
        )