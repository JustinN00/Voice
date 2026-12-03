import socket

UDP_IP = '0.0.0.0'
UDP_PORT = 5005

class Server:
    def __init__(self):
        self.clients = set()
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setblocking(False)
        self.sock.bind((UDP_IP, UDP_PORT))
        
    def listen_and_distribute(self, feedback = False):
        while True:
            try:
                data, addr = self.sock.recvfrom(65535)

                if addr not in self.clients:
                    print(f"New client: {addr[0]}:{addr[1]}")
                    self.clients.add(addr)

                for client in self.clients:
                    if (client != addr) or feedback:
                        self.sock.sendto(data, client)

            except BlockingIOError:
                continue


if __name__ == "__main__":
    Server().listen_and_distribute(feedback=True)







