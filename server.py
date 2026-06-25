from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from urllib.parse import urlparse, parse_qs

def operations(a, b, op):
    if op == "add":
        return a + b
    elif op == "subtract":
        return a - b
    elif op == "multiply":
        return a * b
    elif op == "divide":
        if b == 0:
            return "Error: cannot divide by 0"
        return a / b
    else:
        return "Invalid operator"

class requests(BaseHTTPRequestHandler):
    def do_GET(self):
        url_data = urlparse(self.path)
        mypath = url_data.path
        queries = parse_qs(url_data.query)
        
        a = int(queries.get('a', [0])[0])
        b = int(queries.get('b', [0])[0])

        if mypath == "/add":
            res = operations(a, b, "add")
            operator = "addition"
        elif mypath == "/subtract":
            res = operations(a, b, "subtract")
            operator = "subtraction"
        elif mypath == "/multiply":
            res = operations(a, b, "multiply")
            operator = "multiplication"
        elif mypath == "/divide":
            res = operations(a, b, "divide")
            operator = "division"
        else:
            self.send_response(404)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"error": "endpoint not found"}).encode('utf-8'))
            return

        answer = {
            'a': a,
            'b': b,
            'operation': operator,
            'result': res
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(answer).encode('utf-8'))

if __name__ == "__main__":
    address = ('localhost', 5000)
    http = HTTPServer(address, requests)
    print("Server running on port 5000")
    http.serve_forever()
