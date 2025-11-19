import socket
import json


class TCPRouterClient:

    def __init__(self, controller_ip="127.0.0.1", controller_port=9000):
        self.ip = controller_ip
        self.port = controller_port

    def send(self, router_id: int, msg_type: str, payload: dict):
        packet = {
            "router_id": router_id,
            "type": msg_type,
            "payload": payload
        }

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.connect((self.ip, self.port))

        sock.send(json.dumps(packet).encode())
        response = sock.recv(4096).decode()
        sock.close()

        return json.loads(response)
