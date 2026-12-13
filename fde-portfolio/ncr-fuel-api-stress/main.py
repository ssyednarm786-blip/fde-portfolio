import json, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        status = 200 if body.get("gallons", 0) > 0 else 400
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass

class Server(ThreadingHTTPServer):
    request_queue_size = 128

def send(url, gallons):
    req = urllib.request.Request(url, json.dumps({"gallons": gallons}).encode())
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=10) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code

def run(amounts):
    server = Server(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/sale"
    try:
        with ThreadPoolExecutor(max_workers=50) as pool:
            return list(pool.map(lambda g: send(url, g), amounts))
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    codes = run([10] * 1000)
    print(f"{codes.count(200)}/1000 succeeded")
