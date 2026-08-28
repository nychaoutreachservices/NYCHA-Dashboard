import http.server, os

os.chdir("/Users/rujujoshi/Downloads/NYCHA Outreach Services Claude")

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

http.server.HTTPServer(("", 3456), Handler).serve_forever()
