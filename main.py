import socket
SERVER_HOST = '0.0.0.0'
SERVER_PORT = 8000
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((SERVER_HOST, SERVER_PORT))
server_socket.listen(5)

print(F"Server is listening on port {SERVER_PORT}...")
while True:
    client_socket, client_address = server_socket.accept()
    print(F"Client {client_address} connected.")
    request  = client_socket.recv(1024).decode()
