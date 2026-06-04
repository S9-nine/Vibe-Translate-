import http.server
import socketserver
import webbrowser
import threading
import time
import os
import sys

# Ensure we serve files from the directory where this script is located
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.server.SimpleHTTPRequestHandler

class MyServer(socketserver.TCPServer):
    allow_reuse_address = True

# Binds to an automatically available port to avoid conflicts
try:
    with MyServer(("127.0.0.1", 0), Handler) as httpd:
        port = httpd.server_address[1]
        url = f"http://127.0.0.1:{port}/translator.html"
        print(f"LinguaSwift is running at: {url}")
        print("Press Ctrl+C to close the server.")
        
        # Open the default web browser in a background thread
        def open_browser():
            time.sleep(0.5)
            webbrowser.open(url)
        
        threading.Thread(target=open_browser, daemon=True).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down server...")
            httpd.server_close()
            sys.exit(0)
except Exception as e:
    print(f"Failed to start server: {e}")
    input("Press Enter to exit...")
