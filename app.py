from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message="Welcome to my Render-deployed Flask API!")

@app.route('/hello/<name>')
def hello(name):
    return jsonify(greeting=f"Hello, {name}! Welcome to the Render app.")

@app.route('/status')
def status():
    return jsonify(status="Running", service="Flask API on Render")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
