from mysql.connector import pooling
from mysql.connector.errors import ProgrammingError, InterfaceError
from config import ConfigRouter, ConfigController  # ✅ ambas configs

# ===== POOLS GLOBALES =====
_pool_router = None
_pool_controller = None


# ==============================
#   POOL PARA DB_ROUTER
# ==============================
def init_pool_router():
    global _pool_router
    if _pool_router is None:
        try:
            _pool_router = pooling.MySQLConnectionPool(
                pool_name='router_pool',
                pool_size=5,
                host=ConfigRouter.MYSQL_HOST,
                port=ConfigRouter.MYSQL_PORT,
                user=ConfigRouter.MYSQL_USER,
                password=ConfigRouter.MYSQL_PASSWORD,
                database=ConfigRouter.MYSQL_DB,
                autocommit=True,
            )
            print("INFO: Pool de conexiones para 'db_router' inicializado correctamente.")
        except (ProgrammingError, InterfaceError) as e:
            _pool_router = None
            print(f"FATAL ERROR: No se pudo inicializar el pool de 'db_router'. Detalles: {e}")
            raise ConnectionError("Error al conectar con la base de datos 'db_router'.") from e


def get_conn_router():
    """Obtiene una conexión desde el pool de db_router."""
    if _pool_router is None:
        init_pool_router()
    try:
        conn = _pool_router.get_connection()  # type: ignore
        if conn is None:
            raise RuntimeError("El pool de 'db_router' está vacío o falló en entregar una conexión.")
        return conn
    except Exception as e:
        print(f"ERROR: No se pudo obtener conexión de 'db_router'. Detalles: {e}")
        raise ConnectionError("Fallo al obtener conexión desde el pool 'db_router'.") from e


# ==============================
#   POOL PARA DB_CONTROLLER
# ==============================
def init_pool_controller():
    """Inicializa el pool de conexiones para la base db_controller."""
    global _pool_controller
    if _pool_controller is None:
        try:
            _pool_controller = pooling.MySQLConnectionPool(
                pool_name='controller_pool',
                pool_size=5,
                host=ConfigController.MYSQL_HOST,
                port=ConfigController.MYSQL_PORT,
                user=ConfigController.MYSQL_USER,
                password=ConfigController.MYSQL_PASSWORD,
                database=ConfigController.MYSQL_DB,
                autocommit=True,
            )
            print("INFO: Pool de conexiones para 'db_controller' inicializado correctamente.")
        except (ProgrammingError, InterfaceError) as e:
            _pool_controller = None
            print(f"FATAL ERROR: No se pudo inicializar el pool de 'db_controller'. Detalles: {e}")
            raise ConnectionError("Error al conectar con la base de datos 'db_controller'.") from e


def get_conn_controller():
    """Obtiene una conexión desde el pool de db_controller."""
    if _pool_controller is None:
        init_pool_controller()
    try:
        conn = _pool_controller.get_connection()  # type: ignore
        if conn is None:
            raise RuntimeError("El pool de 'db_controller' está vacío o falló en entregar una conexión.")
        return conn
    except Exception as e:
        print(f"ERROR: No se pudo obtener conexión de 'db_controller'. Detalles: {e}")
        raise ConnectionError("Fallo al obtener conexión desde el pool 'db_controller'.") from e


def init_pool():
    return None