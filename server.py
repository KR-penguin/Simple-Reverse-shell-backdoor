import socket

ServerIP = "172.16.1.169"  # 모든 네트워크 인터페이스에서 연결 수락
ServerPort = 8000     # 서버의 포트

def start_listener(host, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(1)
    print(f"Listening on {host}:{port}...")

    conn, addr = server.accept()
    print(f"Connection received from {addr}")

    while True:
        # 서버에서 명령 입력
        command = input("Enter command to execute (or 'exit' to close connection): ")
        conn.send(command.encode("utf-8"))

        if command.lower() == "exit":
            print("Closing connection...")
            break

        # 클라이언트로부터 결과 수신
        output = conn.recv(4096).decode("utf-8")
        print(f"Output:\n{output}")

    conn.close()
    server.close()

if __name__ == "__main__":
    start_listener(ServerIP, ServerPort)