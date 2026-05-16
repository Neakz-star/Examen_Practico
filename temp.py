from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import threading
import webbrowser


PORT = 8000


def main() -> None:
        root = Path(__file__).resolve().parent
        os.chdir(root)

        server = ThreadingHTTPServer(("localhost", PORT), SimpleHTTPRequestHandler)
        threading.Thread(target=server.serve_forever, daemon=True).start()

        url = f"http://localhost:{PORT}/CreditCards.html"
        print(f"Servidor activo en {url}")
        webbrowser.open_new_tab(url)

        try:
                threading.Event().wait()
        except KeyboardInterrupt:
                print("\nServidor detenido")
                server.shutdown()


if __name__ == "__main__":
        main()