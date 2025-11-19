from model.message_controller import MessageController
from dao.message_controller_dao import MessageControllerDAO


class MessageControllerControl:

    @staticmethod
    def list():
        return MessageControllerDAO.list_all()

    @staticmethod
    def get(message_id: int):
        return MessageControllerDAO.get(message_id)

    @staticmethod
    def receive_message(msg: MessageController):
        if not msg.router_id:
            raise ValueError("El mensaje debe tener un router_id")
        MessageControllerDAO.create(msg)

    @staticmethod
    def delete(message_id: int):
        if not MessageControllerDAO.delete(message_id):
            raise ValueError("Mensaje no encontrado para eliminar")
