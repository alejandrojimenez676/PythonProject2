import argparse
import csv
import sys
from typing import List

# Inicializa conexión y controladores
from dao.connection import init_pool
from model.router import Router
from model.port import Port
from control.router_controller import RouterController
from control.port_controller import PortController
from control.neighbor_controller import RouterNeighborController
from control.controller_control import ControllerControl
from model.controller import Controller
from control.router_control_control import RouterControlControl
from model.router_control import RouterControl


from dao.connection import get_conn_router, get_conn_controller

# -------------------------------
#  PARSER PRINCIPAL
# -------------------------------
def parse_args(argv: List[str]):
    p = argparse.ArgumentParser(
        prog="networkdb",
        description="NetworkDB CLI — Gestión de Routers y Puertos (CRUD completo)"
    )
    sub = p.add_subparsers(dest="entity")

    # -------------------------------
    # SUBPARSER PARA CONTROLLER-CONTROL
    # -------------------------------
    controller_p = sub.add_parser("controller-control", help="Controlador principal")
    _add_controller_control_commands(controller_p)

    # -------------------------------
    # SUBPARSER PARA ROUTER-CONTROL
    # -------------------------------
    rctl_p = sub.add_parser("router-control", help="Routers registrados en el controlador")
    _add_router_control_commands(rctl_p)

    # -------------------------------
    # SUBPARSER PARA MESSAGE-CONTROLLER
    # -------------------------------
    msg_p = sub.add_parser("messages", help="Mensajes recibidos por el controlador")
    _add_message_controller_commands(msg_p)

    # -------------------------------
    # SUBPARSER PARA CALCULATE-ROUTE
    # -------------------------------
    route_p = sub.add_parser("routes", help="Rutas calculadas")
    _add_calculate_route_commands(route_p)

    # -------------------------------
    # SUBPARSER PARA TCP-SERVER / TCP-CLIENT
    # -------------------------------
    tcp_p = sub.add_parser("tcp", help="TCP tools")
    _add_tcp_commands(tcp_p)

    # -------------------------------
    # SUBPARSER PARA ROUTERS
    # -------------------------------
    router_p = sub.add_parser("router", help="Operaciones sobre routers")
    _add_router_commands(router_p)

    # -------------------------------
    # SUBPARSER PARA PORTS
    # -------------------------------
    port_p = sub.add_parser("port", help="Operaciones sobre puertos")
    _add_port_commands(port_p)

    # -------------------------------
    # SUBPARSER PARA NEIGHBORS
    # -------------------------------
    neighbor_p = sub.add_parser("neighbor", help="Gestión de vecinos")
    neighbor_sp = neighbor_p.add_subparsers(dest="subcommand", required=True)

    # Listar todos
    neighbor_list = neighbor_sp.add_parser("list", help="Listar todos los vecinos")

    # Listar por router
    nbr_list_by = neighbor_sp.add_parser("list-by-router", help="Listar vecinos por router")
    nbr_list_by.add_argument("id_router", type=int)

    # Agregar
    nbr_add = neighbor_sp.add_parser("add", help="Agregar vecino")
    nbr_add.add_argument("id_router", type=int)
    nbr_add.add_argument("ip_neighbor", type=str)
    nbr_add.add_argument("cost", type=int)
    nbr_add.add_argument("--state", default="active")

    # Eliminar
    nbr_del = neighbor_sp.add_parser("delete", help="Eliminar vecino")
    nbr_del.add_argument("id_neighbor", type=int)

    return p.parse_args(argv)


# -------------------------------
#  COMANDOS PARA ROUTER
# -------------------------------
def _add_router_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar routers")

    ps = sub.add_parser("show", help="Mostrar router por ID")
    ps.add_argument("--id", type=int, required=True)

    pa = sub.add_parser("add", help="Agregar nuevo router")
    _add_common_router_args(pa, include_id=False)

    pu = sub.add_parser("update", help="Actualizar router")
    _add_common_router_args(pu, include_id=True)

    pd = sub.add_parser("delete", help="Eliminar router por ID")
    pd.add_argument("--id", type=int, required=True)

    pexp = sub.add_parser("export", help="Exportar routers a CSV/TSV")
    pexp.add_argument("--format", choices=["csv", "tsv"], default="csv")
    pexp.add_argument("--out", required=True)

    pimp = sub.add_parser("import", help="Importar routers desde CSV/TSV")
    pimp.add_argument("--format", choices=["csv", "tsv"], default="csv")
    pimp.add_argument("--in", dest="infile", required=True)


def _add_common_router_args(sp, include_id: bool):
    if include_id:
        sp.add_argument("--id", type=int, required=True)
    sp.add_argument("--name", required=True)
    sp.add_argument("--ip", required=True)
    sp.add_argument("--port", type=int, required=True)
    sp.add_argument("--status", choices=["ACTIVE", "INACTIVE"], default="ACTIVE")


# -------------------------------
#  COMANDOS PARA PORT
# -------------------------------
def _add_port_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar puertos")

    ps = sub.add_parser("show", help="Mostrar puerto por ID")
    ps.add_argument("--id", type=int, required=True)

    pa = sub.add_parser("add", help="Agregar nuevo puerto")
    _add_common_port_args(pa, include_id=False)

    pu = sub.add_parser("update", help="Actualizar puerto")
    _add_common_port_args(pu, include_id=True)

    pd = sub.add_parser("delete", help="Eliminar puerto por ID")
    pd.add_argument("--id", type=int, required=True)

    pexp = sub.add_parser("export", help="Exportar puertos a CSV/TSV")
    pexp.add_argument("--format", choices=["csv", "tsv"], default="csv")
    pexp.add_argument("--out", required=True)

    pimp = sub.add_parser("import", help="Importar puertos desde CSV/TSV")
    pimp.add_argument("--format", choices=["csv", "tsv"], default="csv")
    pimp.add_argument("--in", dest="infile", required=True)


def _add_common_port_args(sp, include_id: bool):
    if include_id:
        sp.add_argument("--id", type=int, required=True)
    sp.add_argument("--router-id", type=int, required=True)
    sp.add_argument("--port-number", type=int, required=True)
    sp.add_argument("--port-name", required=False)
    sp.add_argument("--status", choices=["up", "down"], default="up")
    sp.add_argument("--speed", required=False)


# # -------------------------------
# #  FUNCIONES PRINCIPALES
# # -------------------------------
# def main(argv: List[str] | None = None):
#     args = parse_args(argv or sys.argv[1:])
#     init_pool()
#
#     if args.entity == "router":
#         return _handle_router(args)
#     elif args.entity == "port":
#         return _handle_port(args)
#     elif args.entity == "neighbor":
#         return _handle_neighbor(args)

def _add_controller_control_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar controladores")

    ps = sub.add_parser("show", help="Mostrar controlador")
    ps.add_argument("--id", type=int, required=True)

    pa = sub.add_parser("add", help="Registrar controlador")
    pa.add_argument("--name", required=True)
    pa.add_argument("--ip", required=False)
    pa.add_argument("--algorithm", required=False)

    pu = sub.add_parser("update", help="Actualizar controlador")
    pu.add_argument("--id", type=int, required=True)
    pu.add_argument("--name")
    pu.add_argument("--ip")
    pu.add_argument("--algorithm")
    pu.add_argument("--version")

    pd = sub.add_parser("delete", help="Eliminar controlador")
    pd.add_argument("--id", type=int, required=True)

def _add_router_control_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar routers conectados")

    ps = sub.add_parser("show", help="Mostrar router del sistema de control")
    ps.add_argument("--id", type=int, required=True)

    pa = sub.add_parser("add", help="Agregar router al controlador")
    pa.add_argument("--ip", required=True)
    pa.add_argument("--cost", type=int, required=True)
    pa.add_argument("--state", choices=["active", "inactive"], default="active")
    pa.add_argument("--controller", type=int, required=False)

    pu = sub.add_parser("update", help="Actualizar router-control")
    pu.add_argument("--id", type=int, required=True)
    pu.add_argument("--ip")
    pu.add_argument("--cost", type=int)
    pu.add_argument("--state", choices=["active", "inactive"])
    pu.add_argument("--controller", type=int)

    pd = sub.add_parser("delete", help="Eliminar router-control")
    pd.add_argument("--id", type=int, required=True)

def _add_message_controller_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar mensajes")

    ps = sub.add_parser("show", help="Mostrar mensaje")
    ps.add_argument("--id", type=int, required=True)

    pd = sub.add_parser("delete", help="Eliminar mensaje")
    pd.add_argument("--id", type=int, required=True)

def _add_calculate_route_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="Listar rutas calculadas")

    pa = sub.add_parser("add", help="Calcular y registrar nueva ruta")
    pa.add_argument("--origin", required=True)
    pa.add_argument("--destination", required=True)
    pa.add_argument("--controller", type=int, required=True)

    pd = sub.add_parser("delete", help="Eliminar ruta")
    pd.add_argument("--id", type=int, required=True)


def _add_tcp_commands(parent):
    sub = parent.add_subparsers(dest="cmd", required=True)

    srv = sub.add_parser("server", help="Iniciar servidor TCP")
    srv.add_argument("--port", type=int, default=9000)

    cli = sub.add_parser("send", help="Enviar mensaje desde router")
    cli.add_argument("--router-id", type=int, required=True)
    cli.add_argument("--type", required=True)
    cli.add_argument("--payload", required=True)
    cli.add_argument("--ip", default="127.0.0.1")
    cli.add_argument("--port", type=int, default=9000)


def main(argv: List[str] | None = None):
    # Si no hay argumentos, prueba conexión y termina
    if argv is None:
        argv = sys.argv[1:]

    if len(argv) == 0:
        print("\n===== NetworkDB CLI =====")
        print("Debes usar una de las siguientes entidades:")
        print("  controller-control")
        print("  router-control")
        print("  router")
        print("  port")
        print("  neighbor")
        print("  messages")
        print("  routes")
        print("  tcp")
        print("\nEjemplo:")
        print("  python main.py router list")
        return 0

    # Solo si hay argumentos, analizamos con argparse
    args = parse_args(argv)
    init_pool()

    if args.entity == "router":
        return _handle_router(args)
    elif args.entity == "port":
        return _handle_port(args)
    elif args.entity == "neighbor":
       return _handle_neighbor(args)
    elif args.entity == "controller-control":
        return _handle_controller_control(args)

    elif args.entity == "router-control":
        return _handle_router_control(args)

    elif args.entity == "messages":
        return _handle_messages(args)

    elif args.entity == "routes":
        return _handle_routes(args)

    elif args.entity == "tcp":
        return _handle_tcp(args)


# -------------------------------
#  MANEJO DE ROUTERS
# -------------------------------
def _handle_router(args):
    ctl = RouterController()

    try:
        if args.cmd == "list":
            items = ctl.list()
            _print_router_table(items)

        elif args.cmd == "show":
            r = ctl.get(args.id)
            if not r:
                print("Router no encontrado", file=sys.stderr)
                return 1
            _print_router(r)

        elif args.cmd == "add":
            r = Router(
                id_router=None,
                name=args.name,
                ip_address=args.ip,
                port=args.port,
                status=args.status
            )
            ctl.add(r)
            print("Router creado correctamente")

        elif args.cmd == "update":
            r = Router(
                id_router=args.id,
                name=args.name,
                ip_address=args.ip,
                port=args.port,
                status=args.status
            )
            ctl.update(r)
            print("Router actualizado correctamente")

        elif args.cmd == "delete":
            ctl.delete(args.id)
            print("Router eliminado")

        elif args.cmd == "export":
            items = ctl.list()
            _export_items(items, args.out, args.format, "router")
            print(f"Exportados {len(items)} routers -> {args.out}")

        elif args.cmd == "import":
            items = _import_routers(args.infile, args.format)
            ctl.bulk_upsert(items)
            print(f"Importados {len(items)} routers desde {args.infile}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


# -------------------------------
#  MANEJO DE PORTS
# -------------------------------
def _handle_port(args):
    ctl = PortController()

    try:
        if args.cmd == "list":
            items = ctl.list()
            _print_port_table(items)

        elif args.cmd == "show":
            p = ctl.get(args.id)
            if not p:
                print("Puerto no encontrado", file=sys.stderr)
                return 1
            _print_port(p)

        elif args.cmd == "add":
            p = Port(
                port_id=None,
                id_router=args.id_router,
                port_number=args.port_number,
                port_name=args.port_name,
                status=args.status,
                speed=args.speed
            )
            ctl.add(p)
            print("Puerto creado correctamente")

        elif args.cmd == "update":
            p = Port(
                port_id=args.id,
                id_router=args.id_router,
                port_number=args.port_number,
                port_name=args.port_name,
                status=args.status,
                speed=args.speed
            )
            ctl.update(p)
            print("Puerto actualizado correctamente")

        elif args.cmd == "delete":
            ctl.delete(args.id)
            print("Puerto eliminado")

        elif args.cmd == "export":
            items = ctl.list()
            _export_items(items, args.out, args.format, "port")
            print(f"Exportados {len(items)} puertos -> {args.out}")

        elif args.cmd == "import":
            items = _import_ports(args.infile, args.format)
            for p in items:
                ctl.add(p)
            print(f"Importados {len(items)} puertos desde {args.infile}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

def _handle_neighbor(args):
    controller = RouterNeighborController()

    if args.subcommand == "list":
        neighbors = controller.list()
        _print_neighbor_table(neighbors)

    elif args.subcommand == "list-by-router":
        neighbors = controller.list_by_router(args.id_router)
        _print_neighbor_table(neighbors)

    elif args.subcommand == "add":
        new_id = controller.upsert(args.id_router, args.ip_neighbor, args.cost, args.state)
        print(f"Vecino agregado con id: {new_id}")

    elif args.subcommand == "delete":
        deleted = controller.delete(args.id_neighbor)
        print("Vecino eliminado" if deleted else "No se encontró el vecino")

def _handle_controller_control(args):
    ctl = ControllerControl()

    if args.cmd == "list":
        items = ctl.list()
        for c in items:
            print(c)

    elif args.cmd == "show":
        obj = ctl.get(args.id)
        print(obj)

    elif args.cmd == "add":
        obj = Controller(
            controller_id=None,
            name=args.name,
            ip_address=args.ip,
            algorithm=args.algorithm
        )
        ctl.register(obj)
        print("Controlador registrado.")

    elif args.cmd == "update":
        obj = Controller(
            controller_id=args.id,
            name=args.name,
            ip_address=args.ip,
            algorithm=args.algorithm,
            version=args.version
        )
        ctl.update(obj)
        print("Controlador actualizado.")

    elif args.cmd == "delete":
        ctl.delete(args.id)
        print("Controlador eliminado.")


def _handle_router_control(args):
    ctl = RouterControlControl()

    if args.cmd == "list":
        for r in ctl.list():
            print(r)

    elif args.cmd == "show":
        print(ctl.get(args.id))

    elif args.cmd == "add":
        obj = RouterControl(
            router_id=None,
            ip_address=args.ip,
            cost=args.cost,
            state=args.state,
            controller_id=args.controller
        )
        ctl.register_router(obj)
        print("Router-control agregado.")

    elif args.cmd == "update":
        obj = RouterControl(
            router_id=args.id,
            ip_address=args.ip,
            cost=args.cost,
            state=args.state,
            controller_id=args.controller
        )
        ctl.update_router(obj)
        print("Router-control actualizado.")

    elif args.cmd == "delete":
        ctl.delete_router(args.id)
        print("Router-control eliminado.")


def _handle_messages(args):
    from control.message_controller_control import MessageControllerControl
    ctl = MessageControllerControl()

    if args.cmd == "list":
        for m in ctl.list():
            print(m)

    elif args.cmd == "show":
        print(ctl.get(args.id))

    elif args.cmd == "delete":
        ctl.delete(args.id)
        print("Mensaje eliminado.")


def _handle_routes(args):
    from control.calculate_route_control import CalculateRouteControl
    ctl = CalculateRouteControl()

    if args.cmd == "list":
        for r in ctl.list():
            print(r)

    elif args.cmd == "add":
        obj = ctl.calculate(args.origin, args.destination, args.controller)
        print("Ruta registrada:", obj)

    elif args.cmd == "delete":
        ctl.delete(args.id)
        print("Ruta eliminada.")

def _handle_tcp(args):
    if args.cmd == "server":
        from control.tcp_server import TCPControllerServer
        srv = TCPControllerServer(port=args.port)
        srv.start()

    elif args.cmd == "send":
        from control.tcp_client import TCPRouterClient
        cli = TCPRouterClient(args.ip, args.port)
        resp = cli.send(args.router_id, args.type, args.payload)
        print("Respuesta:", resp)



# -------------------------------
#  IMPRESIÓN Y UTILIDADES
# -------------------------------
def _print_router_table(items: List[Router]):
    if not items:
        print("(sin routers)")
        return
    headers = ["id_router", "name", "ip_address", "port", "status"]
    rows = [headers]
    for r in items:
        rows.append([r.id_router, r.name, r.ip_address, r.port, r.status])
    _print_aligned(rows)


def _print_port_table(items: List[Port]):
    if not items:
        print('(empty)')
        return
    headers = ['port_id', 'id_router', 'port_number', 'port_name', 'status', 'speed']
    rows = [headers]
    for p in items:
        rows.append([p.port_id, p.id_router, p.port_number, p.port_name, p.status, p.speed])
    _print_aligned(rows)

def _print_neighbor_table(items):
    if not items:
        print("(sin vecinos)")
        return

    headers = ["id_neighbor", "id_router", "ip_neighbor", "cost", "state", "last_communication"]
    rows = [headers]
    for n in items:
        rows.append([
            n.id_neighbor,
            n.id_router,
            n.ip_neighbor,
            n.cost,
            n.state,
            n.last_communication
        ])

    _print_aligned(rows)

def _print_router(r: Router):
    print(f"id_router: {r.id_router}")
    print(f"name: {r.name}")
    print(f"ip_address: {r.ip_address}")
    print(f"port: {r.port}")
    print(f"status: {r.status}")


def _print_port(p: Port):
    print(f"port_id: {p.port_id}")
    print(f"id_router: {p.id_router}")
    print(f"port_number: {p.port_number}")
    print(f"port_name: {p.port_name}")
    print(f"status: {p.status}")
    print(f"speed: {p.speed}")


def _print_aligned(rows):
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    for i, row in enumerate(rows):
        print(" ".join(str(cell).ljust(widths[j]) for j, cell in enumerate(row)))
        if i == 0:
            print(" ".join("-" * w for w in widths))


# -------------------------------
#  EXPORT / IMPORT
# -------------------------------
def _export_items(items, out_path, fmt, entity):
    delim = "," if fmt == "csv" else "\t"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=delim)

        if entity == "router":
            w.writerow(["id_router", "name", "ip_address", "port", "status"])
            for r in items:
                w.writerow([r.id_router, r.name, r.ip_address, r.port, r.status])
        else:
            w.writerow(["port_id", "id_router", "port_number", "port_name", "status", "speed"])
            for p in items:
                w.writerow([p.port_id, p.id_router, p.port_number, p.port_name, p.status, p.speed])


def _import_routers(in_path, fmt) -> List[Router]:
    delim = "," if fmt == "csv" else "\t"
    items: List[Router] = []
    with open(in_path, "r", newline="", encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter=delim)
        for row in r:
            items.append(Router(
                id_router=int(row["id_router"]) if row["id_router"] else None,
                name=row["name"],
                ip_address=row["ip_address"],
                port=int(row["port"]),
                status=row["status"]
            ))
    return items


def _import_ports(in_path, fmt) -> List[Port]:
    delim = "," if fmt == "csv" else "\t"
    items: List[Port] = []
    with open(in_path, "r", newline="", encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter=delim)
        for row in r:
            items.append(Port(
                port_id=int(row["port_id"]) if row["port_id"] else None,
                id_router=int(row["id_router"]),
                port_number=int(row["port_number"]),
                port_name=row.get("port_name"),
                status=row["status"],
                speed=row.get("speed")
            ))
    return items


# # -------------------------------
# #  ENTRY POINT
# # -------------------------------
# if __name__ == "__main__":
#     sys.exit(main())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))