from flask import Flask, render_template

def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return "TaskFlow is running!"

    @app.route("/dashboard")
    def dashboard():
        return render_template("dashboard.html")

    @app.route("/tasks")
    def tasks():
        return render_template("tasks.html")

    return app