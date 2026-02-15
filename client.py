import socket
import threading

class ChatClient:
    def __init__(self, host='127.0.0.1', port=5555):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.connect((host, port))
        print(f"Connected to chat server at {host}:{port}")

    def receive_messages(self):
        """Continuously listen for incoming messages and print them."""
        while True:
            try:
                message = self.server.recv(1024).decode('utf-8')
                if message:
                    print(f"\n[Other]: {message}")
            except:
                print("Disconnected from server.")
                self.server.close()
                break

    def send_messages(self):
        """Read user input and send it to the server."""
        while True:
            msg = input()
            if msg.lower() == '/quit':
                self.server.close()
                break
            try:
                self.server.send(msg.encode('utf-8'))
            except:
                break

    def start(self):
        # Start receiving thread
        recv_thread = threading.Thread(target=self.receive_messages)
        recv_thread.daemon = True
        recv_thread.start()

        # Main thread handles sending
        self.send_messages()

if __name__ == "__main__":
    # Replace with the server's IP if not running locally
    client = ChatClient(host='127.0.0.1', port=5555)
    client.start()