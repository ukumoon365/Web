from flask import Flask as fl
app = fl(__name__)

@app.route('/')
def hello():
    return 'Hello World'