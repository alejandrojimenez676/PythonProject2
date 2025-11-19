from typing import List, Optional
from dao.connection import get_conn_controller
from model.message_controller import MessageController


class MessageControllerDAO:
    TABLE = "message_controller"

    @staticmethod
    def list_all() -> List[MessageController]:
        sql = f"""
        SELECT message_id, router_id, type, data, datetime
        FROM {MessageControllerDAO.TABLE}
        ORDER BY message_id
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql)
                return [MessageController(**row) for row in cur.fetchall()]

    @staticmethod
    def get(message_id: int) -> Optional[MessageController]:
        sql = f"""
        SELECT message_id, router_id, type, data, datetime
        FROM {MessageControllerDAO.TABLE}
        WHERE message_id = %s
        """
        with get_conn_controller() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (message_id,))
                row = cur.fetchone()
                return MessageController(**row) if row else None

    @staticmethod
    def create(msg: MessageController):
        sql = f"""
        INSERT INTO {MessageControllerDAO.TABLE}
        (router_id, type, data)
        VALUES (%s, %s, %s)
        """
        params = (msg.router_id, msg.type, msg.data)
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    @staticmethod
    def delete(message_id: int) -> bool:
        sql = f"DELETE FROM {MessageControllerDAO.TABLE} WHERE message_id=%s"
        with get_conn_controller() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (message_id,))
                return cur.rowcount > 0
