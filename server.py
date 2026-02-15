import socket
import threading

class ChatServer:
    def __init__(self, host='0.0.0.0', port=5555):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind((host, port))
        self.server.listen(2)  # Wait for two clients
        self.clients = []      # Store client sockets
        print(f"Server listening on {host}:{port}")

    def broadcast(self, message, sender):
        """Send message to the other client."""
        for client in self.clients:
            if client != sender:
                try:
                    client.send(message)
                except:
                    client.close()
                    self.remove_client(client)

    def remove_client(self, client):
        if client in self.clients:
            self.clients.remove(client)

    def handle_client(self, client_socket):
        """Receive messages from one client and broadcast to the other."""
        while True:
            try:
                message = client_socket.recv(1024)
                if not message:
                    break
                print(f"Received: {message.decode('utf-8')}")
                self.broadcast(message, client_socket)
            except:
                break

        client_socket.close()
        self.remove_client(client_socket)
        print("A client disconnected.")

    def start(self):
        while len(self.clients) < 2:
            client_socket, addr = self.server.accept()
            self.clients.append(client_socket)
            print(f"Connected to {addr}")
            # Start a thread for this client
            thread = threading.Thread(target=self.handle_client, args=(client_socket,))
            thread.daemon = True
            thread.start()

        print("Two clients connected. Chat is live.")
        # Keep the server running until both clients disconnect
        while len(self.clients) > 0:
            pass
        print("Server shutting down.")
        self.server.close()

if __name__ == "__main__":
    server = ChatServer()
    server.start()