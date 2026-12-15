import http.server
import socketserver
import urllib.parse
import os
from datetime import datetime

HOST = "127.0.0.1"
PORT = 8080
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
LOG_FILE = os.path.join(BASE_DIR, "demo_audit_log.txt")

SCENARIOS = {
    "1": ("Scenario 1 - Examination Portal UI Demo", "scenario_1.html"),
    "2": ("Scenario 2 - Scholarship Portal UI Demo", "scenario_2.html"),
    "3": ("Scenario 3 - Internship Registration UI Demo", "scenario_3.html"),
    "4": ("Scenario 4 - Placement Cell Verification UI Demo", "scenario_4.html"),
}


def make_handler(scenario_num: str, template_file: str):
    class DemoHandler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/" or self.path == "/index.html":
                file_path = os.path.join(TEMPLATES_DIR, template_file)
                self._serve_html(file_path)
            else:
                self.send_error(404, "Page Not Found")

        def do_POST(self):
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length).decode("utf-8", errors="replace")
            parsed_fields = urllib.parse.parse_qs(post_data, keep_blank_values=True)

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            user_agent = self.headers.get("User-Agent", "Unknown")

            log_lines = [
                f"[{timestamp}] Scenario {scenario_num} Submission",
                f"  User-Agent: {user_agent}",
                "  Submitted Fields:",
            ]
            for key, values in parsed_fields.items():
                val_str = ", ".join(values)
                log_lines.append(f"    - {key}: {val_str}")
            log_lines.append("-" * 50)

            log_entry = "\n".join(log_lines) + "\n"
            print("\n" + log_entry, end="")

            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(log_entry)

            feedback_path = os.path.join(TEMPLATES_DIR, "feedback.html")
            self._serve_html(feedback_path)

        def _serve_html(self, file_path: str):
            try:
                with open(file_path, "rb") as f:
                    content = f.read()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
            except FileNotFoundError:
                self.send_error(404, f"Template not found: {file_path}")

        def log_message(self, format, *args):
            # Suppress default HTTP request logging to keep terminal output clean
            pass

    return DemoHandler


def main():
    print("=" * 60)
    print("UNIVERSITY PORTAL UI & SECURITY AWARENESS DEMO (LOCALHOST)")
    print("=" * 60)
    for key, (label, _) in SCENARIOS.items():
        print(f"  {key}. {label}")
    print("  Enter any other number to exit")
    print("=" * 60)

    choice = input("Select an option: ").strip()

    if choice not in SCENARIOS:
        print("Exiting application...")
        return

    label, template_file = SCENARIOS[choice]
    handler_cls = make_handler(choice, template_file)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((HOST, PORT), handler_cls) as httpd:
        print(f"\nStarting {label}")
        print(f"Serving at: http://{HOST}:{PORT}/")
        print("Press Ctrl+C to stop the server.\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped. Exiting application...")


if __name__ == "__main__":
    main()
