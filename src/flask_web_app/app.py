
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Home | Flask Web</title>
    </head>
    <body>
        <p>
            <a href="/">Home</a>
            <a href="/about">About</a>
        </p>
        <h1>Welcome to My Flask Application!</h1>
        <p>This application is running on macOS.</p>
        <p>Built with Python and Flask.</p>
    </body>
    </html>
    """


@app.route("/about")
def about():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>About | Flusk Web</title>
    </head>
    <body>
        <p>
            <a href="/">Home</a>
            <a href="/about">About</a>
        </p>

        <h1>About This Application</h1>
        <p>Name: Flask Demo Application</p>
        <p>Framework: Flask</p>
        <p>Language: Python</p>
        <p>Environment: macOS</p>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
