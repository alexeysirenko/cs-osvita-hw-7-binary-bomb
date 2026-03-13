#!/usr/bin/env python3

# редирект хосту на 127.0.0.1 у /etc/hosts та допоміжний скрипт на python

import socket
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

HOST = '127.0.0.1'
PORT = 15214

HTTP_RESPONSE = (
    "HTTP/1.1 200 OK\r\n"
    "Content-Type: text/plain\r\n"
    "Content-Length: 2\r\n"
    "Connection: close\r\n"
    "\r\n"
    "OK"
)


def handle_client(client_socket, client_address):
    logging.info(f"Connected by {client_address}")
    try:
        data = client_socket.recv(1024)
        if data:
            logging.info(f"  -> Received: {data.decode(errors='replace')}")
            client_socket.sendall(HTTP_RESPONSE.encode("utf-8"))
            logging.info("    -> Replied with OK")
    except Exception as e:
        logging.error(f"    !! Error handling client {client_address}: {e}")
    finally:
        client_socket.close()


def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        logging.info(f"Server listening on {HOST}:{PORT}")

        while True:
            try:
                client_socket, client_address = server_socket.accept()
                handle_client(client_socket, client_address)
            except KeyboardInterrupt:
                logging.info("Shutting down server.")
                break
            except Exception as e:
                logging.error(f"Server error: {e}")


if __name__ == "__main__":
    run_server()
