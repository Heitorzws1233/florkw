from flask import Flask, Response
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, 'portfolio-florkw.html')

@app.route('/')
def index():
    with open(HTML_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    return Response(content, mimetype='text/html')

if __name__ == '__main__':
    print("=" * 45)
    print("  florkw Portfolio rodando!")
    print(f"  Arquivo: {HTML_FILE}")
    print("  http://26.166.112.152:8080")
    print("=" * 45)
    app.run(host='0.0.0.0', port=8080, debug=False)