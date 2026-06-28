class Server:
    def __init__(self, ip_address):
        self._ip_address = ip_address  # Protected attribute


class CloudServer(Server):
    def __init__(self, ip_address):
        super().__init__(ip_address)

    def get_connection_string(self):
        return f"Connecting to server instance at {self._ip_address}"


server = CloudServer("192.168.1.1")

print(server.get_connection_string())