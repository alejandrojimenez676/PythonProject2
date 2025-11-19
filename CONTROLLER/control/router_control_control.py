from model.router_control import RouterControl
from dao.router_control_dao import RouterControlDAO
from dao.connection import get_conn_controller


class RouterControlControl:

    @staticmethod
    def list():
        return RouterControlDAO.list_all()

    @staticmethod
    def get(router_id: int):
        return RouterControlDAO.get(router_id)

    @staticmethod
    def register_router(router: RouterControl):
        if not router.ip_address:
            raise ValueError("El router debe tener una dirección IP")

        RouterControlDAO.create(router)

    @staticmethod
    def update_router(router: RouterControl):
        if not RouterControlDAO.update(router):
            raise ValueError("No se pudo actualizar router_controller")

    @staticmethod
    def delete_router(router_id: int):
        if not RouterControlDAO.delete(router_id):
            raise ValueError("No existe router en router_controller")

    def mark_active(self, router_id: int):
        sql = """
        UPDATE router_control
        SET state = 'active', last_communication = NOW()
        WHERE router_id = %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (router_id,))
