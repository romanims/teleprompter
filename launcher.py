import functools
import http.server
import os
import socketserver
import sys
import threading
import webbrowser


def get_app_dir():
  if getattr(sys, "frozen", False):
    return os.path.dirname(os.path.abspath(sys.executable))
  return os.path.dirname(os.path.abspath(__file__))


def main():
  app_dir = get_app_dir()
  handler = functools.partial(
      http.server.SimpleHTTPRequestHandler, directory=app_dir
  )

  # Porta 0 pega uma porta livre automaticamente em 127.0.0.1
  with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()

    webbrowser.open(f"http://127.0.0.1:{port}/index.html")
    try:
      thread.join()
    except KeyboardInterrupt:
      httpd.shutdown()


if __name__ == "__main__":
  main()
