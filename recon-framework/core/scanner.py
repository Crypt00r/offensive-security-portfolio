import socket

def scan_ports(target, ports=[80, 443, 8080]):
    open_ports = []

    for port in ports:
        try:
            sock = socket.socket()
            sock.settimeout(1)
            sock.connect((target, port))
            open_ports.append(port)
            sock.close()
        except:
            pass

    return open_ports