import socket

HOST = "127.0.0.1"
PORT = 5000

print("DNS Client (type 'exit' to quit)")

while True:
    domain = input("Enter domain name: ").strip()

    if domain.lower() == "exit":
        break
    if not domain:
        continue

    # Create a TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Connect to DNS server
        client_socket.connect((HOST, PORT))

        # Send domain name to server
        client_socket.sendall(domain.encode())

        # Receive and display the result
        response = client_socket.recv(1024).decode()
        print("Server response:", response)

    except ConnectionRefusedError:
        print("Error: Server is not running. Start DNS_SERVER.py first.")
        break
    finally:
        client_socket.close()
