from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello from Docker Compose!</h1><p>My Python web application is running.</p>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
