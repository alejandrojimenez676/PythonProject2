from typing import List, Optional
from dao.connection import get_conn_router
from model.router import Router


class RouterDAO:
    TABLE = 'router'  # Nombre real de tu tabla

    # -------------------------
    # LISTAR TODOS
    # -------------------------
    @staticmethod
    def list_all(limit: int = 10000, offset: int = 0) -> List[Router]:
        sql = f"""
        SELECT id_router, name, ip_address, port, status, last_update
        FROM {RouterDAO.TABLE}
        ORDER BY id_router
        LIMIT %s OFFSET %s
        """
        with get_conn_router() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (limit, offset))
                return [Router(**row) for row in cur.fetchall()]

    # -------------------------
    # OBTENER POR ID
    # -------------------------
    @staticmethod
    def get(id_router: int) -> Optional[Router]:
        sql = f"""
        SELECT id_router, name, ip_address, port, status, last_update
        FROM {RouterDAO.TABLE}
        WHERE id_router = %s
        """
        with get_conn_router() as cnx:
            with cnx.cursor(dictionary=True) as cur:
                cur.execute(sql, (id_router,))
                row = cur.fetchone()
                return Router(**row) if row else None

    # -------------------------
    # EXISTE
    # -------------------------
    @staticmethod
    def exists(id_router: int) -> bool:
        sql = f"SELECT 1 FROM {RouterDAO.TABLE} WHERE id_router = %s LIMIT 1"
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (id_router,))
                return cur.fetchone() is not None

    # -------------------------
    # CREAR NUEVO
    # -------------------------
    @staticmethod
    def create(router: Router) -> None:
        sql = f"""
        INSERT INTO {RouterDAO.TABLE}
        (name, ip_address, port, status)
        VALUES (%s, %s, %s, %s)
        """
        params = (
            router.name,
            router.ip_address,
            router.port,
            router.status,
        )
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

    # -------------------------
    # ACTUALIZAR
    # -------------------------
    @staticmethod
    def update(router: Router) -> bool:
        sql = f"""
        UPDATE {RouterDAO.TABLE}
        SET name=%s, ip_address=%s, port=%s, status=%s
        WHERE id_router=%s
        """
        params = (
            router.name,
            router.ip_address,
            router.port,
            router.status,
            router.id_router,
        )
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)
                return cur.rowcount > 0

    # -------------------------
    # ELIMINAR
    # -------------------------
    @staticmethod
    def delete(id_router: int) -> bool:
        sql = f"DELETE FROM {RouterDAO.TABLE} WHERE id_router=%s"
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, (id_router,))
                return cur.rowcount > 0

    # -------------------------
    # UPSERT (INSERTAR o ACTUALIZAR)
    # -------------------------
    @staticmethod
    def upsert(router: Router) -> None:
        sql = f"""
        INSERT INTO {RouterDAO.TABLE}
        (id_router, name, ip_address, port, status)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        name=VALUES(name),
        ip_address=VALUES(ip_address),
        port=VALUES(port),
        status=VALUES(status)
        """
        params = (
            router.id_router,
            router.name,
            router.ip_address,
            router.port,
            router.status,
        )
        with get_conn_router() as cnx:
            with cnx.cursor() as cur:
                cur.execute(sql, params)

