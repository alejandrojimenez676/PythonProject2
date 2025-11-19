import socket
import json
import threading

from control.message_controller_control import MessageControllerControl
from model.message_controller import MessageController
from control.router_control_control import RouterControlControl
from control.neighbor_controller import RouterNeighborController

class TCPControllerServer:


    def _process_message(self, msg_type: str, router_id: int, payload: dict):

        print(f"[Procesando] {msg_type} de router {router_id}")

        # Control de routers conectados al controlador
        router_ctl = RouterControlControl()

        # Controlador de vecinos
        router_neighbor_ctl = RouterNeighborController()

        # ----------- 1) HELLO -----------
        if msg_type.upper() == "HELLO":
            print("↪ Actualizando estado del router como ACTIVE")
            router_ctl.mark_active(router_id)
            return

        # ----------- 2) LINK-UPDATE -----------
        if msg_type.upper() == "LINK-UPDATE":
            print("↪ Actualizando link específico")
            router_neighbor_ctl.upsert(
                router_id,
                payload["ip_neighbor"],
                payload["cost"],
                payload.get("state", "active")
            )
            return

        if msg_type.upper() in ("NEIGHBOR-UPDATE", "NEIGHBOR_UPDATE"):
            print("↪ Actualizando TODA la tabla de vecinos del router")

            router_neighbor_ctl.delete_by_router(router_id)

            neighbors = payload

            # Si viene en {"neighbors": [...]}
            if isinstance(payload, dict) and "neighbors" in payload:
                neighbors = payload["neighbors"]

            # Si viene una lista directa, ya está OK

            for n in neighbors:
                router_neighbor_ctl.upsert(
                    router_id,
                    n["ip"],
                    n["cost"],
                    n.get("state", "active")
                )
            return

        # ----------- 4) PORT-UPDATE --------
        if msg_type.upper() == "PORT-UPDATE":
            print("↪ Actualizando puertos")
            #   TODO si quieres manejar tabla port
            return

        print("Mensaje recibido pero sin acción definida.")

    def __init__(self, host="0.0.0.0", port=9000):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self):
        self.socket.bind((self.host, self.port))
        self.socket.listen(10)
        print(f"Servidor TCP del CONTROLADOR escuchando en {self.host}:{self.port}")

        while True:
            conn, addr = self.socket.accept()
            print(f"[+] Conexion entrante de {addr}")

            threading.Thread(target=self.handle_client, args=(conn,), daemon=True).start()

    def handle_client(self, conn):
        try:
            raw = conn.recv(4096).decode()
            if not raw:
                return

            print(f"[RECIBIDO] {raw}")
            data = json.loads(raw)

            msg_type = data["type"]
            payload = data["payload"]
            router_id = data["router_id"]

            # 1) Registrar mensaje
            message = MessageController(
                message_id=None,
                router_id=router_id,
                type=msg_type,
                data=json.dumps(payload)
            )
            MessageControllerControl.receive_message(message)

            # 2) Procesar tipo de mensaje
            self._process_message(msg_type, router_id, payload)

            # 3) Respuesta OK
            response = {"status": "ok"}
            conn.send(json.dumps(response).encode())

        except Exception as e:
            print(f"ERROR TCP: {e}")

        finally:
            conn.close()



