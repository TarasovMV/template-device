import socket

from globals import FALLBACK_HTML, HTML_FILE, HTTP_PORT


# Serves the local HTML page over a minimal HTTP server.
class WebServerService:
    def __init__(self, file_path=HTML_FILE, port=HTTP_PORT):
        self.file_path = file_path
        self.port = port

    # Load HTML from the filesystem or return a fallback page.
    def load_html(self):
        try:
            with open(self.file_path, "r") as html_file:
                return html_file.read()
        except OSError:
            return FALLBACK_HTML

    # Start the blocking HTTP server loop.
    def start(self, html=None):
        if html is None:
            html = self.load_html()

        html_bytes = html.encode("utf-8")
        address = socket.getaddrinfo("0.0.0.0", self.port)[0][-1]
        server = socket.socket()
        server.bind(address)
        server.listen(1)

        print("HTTP server listening on port", self.port)

        while True:
            client, client_address = server.accept()
            print("Client connected:", client_address)

            try:
                client.recv(1024)
                client.send(b"HTTP/1.1 200 OK\r\n")
                client.send(b"Content-Type: text/html; charset=utf-8\r\n")
                client.send(b"Connection: close\r\n\r\n")
                client.sendall(html_bytes)
            except OSError as error:
                print("HTTP error:", error)
            finally:
                client.close()
