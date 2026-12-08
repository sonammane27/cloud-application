from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
    <head>
        <title>Cloud Application</title>
    </head>
    <body style="text-align:center; background-color:lightblue;">
        <h1>Welcome to Cloud Computing</h1>
        <h2>My First Cloud Application</h2>
        <p>Application deployed successfully!</p>
    </body>
    </html>
    """

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
