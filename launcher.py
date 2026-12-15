"""
BCSE437L - Isolated Localhost Security Awareness Demo
Lightweight CLI launcher using Python Standard Library only.
"""

import datetime
import http.server
import json
import socketserver
import webbrowser


HOST = "127.0.0.1"
PORT = 8080


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


class DemoHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/log":
            content_length = int(self.headers.get("Content-Length", 0))
            raw_body = self.rfile.read(content_length)
            try:
                data = json.loads(raw_body.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                data = {}

            timestamp = data.get("timestamp") or datetime.datetime.now(datetime.timezone.utc).isoformat()
            scenario = data.get("scenario", "Unknown Scenario")
            user_agent = data.get("userAgent") or self.headers.get("User-Agent", "Unknown")
            payload = data.get("payload", {})

            print("\n" + "=" * 60)
            print(f"[{timestamp}] DUMMY AUDIT LOG (LOCALHOST)")
            print(f"Scenario   : {scenario}")
            print(f"User-Agent : {user_agent}")
            print("Payload    :")
            print(json.dumps(payload, indent=2))
            print("=" * 60)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
            return

        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        # Keep terminal output focused on dummy audit logs
        pass


def main():
    print("=" * 56)
    print("  BCSE437L - Isolated Localhost Security Awareness Demo")
    print("=" * 56)
    print("  [1] Scenario 01: Examination Portal")
    print("  [2] Scenario 02: Scholarship Disbursement")
    print("  [3] Scenario 03: Internship Fast-Track")
    print("  [4] Scenario 04: Placement Identity Check")
    print("  [0] Exit")
    print("=" * 56)

    while True:
        choice = input("Select an option (0-4): ").strip()
        if choice == "0":
            print("Exiting.")
            return
        if choice in {"1", "2", "3", "4"}:
            break
        print("Invalid choice. Please enter 0, 1, 2, 3, or 4.")

    url = f"http://{HOST}:{PORT}/?scenario={choice}"
    print(f"Serving isolated demo at {url}")
    print("Press Ctrl+C to stop the server.\n")

    with ReusableTCPServer((HOST, PORT), DemoHandler) as httpd:
        webbrowser.open(url)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
