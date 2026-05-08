from flask import Flask

app = Flask(__name__)

@app.route('/health')
def health():
    return 'ok', 200

@app.route('/<name>')
def hello_world(name):
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run(port=5001, host='0.0.0.0')