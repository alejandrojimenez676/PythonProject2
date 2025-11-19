from model.controller import Controller
from dao.controller_dao import ControllerDAO


class ControllerControl:

    @staticmethod
    def list():
        return ControllerDAO.list_all()

    @staticmethod
    def get(controller_id: int):
        return ControllerDAO.get(controller_id)

    @staticmethod
    def register(controller: Controller):
        if not controller.name:
            raise ValueError("El controlador necesita un nombre")

        ControllerDAO.create(controller)

    @staticmethod
    def update(controller: Controller):
        if not ControllerDAO.update(controller):
            raise ValueError("No se pudo actualizar el controlador")

    @staticmethod
    def delete(controller_id: int):
        if not ControllerDAO.delete(controller_id):
            raise ValueError("Controller no encontrado para eliminar")
