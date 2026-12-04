import os
import socket
from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

# Deze tekst pas je aan om de CI/CD-pipeline te testen
WELKOMSTTEKST = "Welkom bij Fitnet – nu automatisch bijgewerkt via CI/CD"

LESSEN = [
    {"tijd": "07:00", "les": "Bootcamp", "trainer": "Menno"},
    {"tijd": "09:30", "les": "Yoga", "trainer": "Sara"},
    {"tijd": "12:00", "les": "Spinning", "trainer": "Daan"},
    {"tijd": "18:30", "les": "Kickboksen", "trainer": "Menno"},
]


@app.route("/")
def index():
    return render_template(
        "index.html",
        welkom=WELKOMSTTEKST,
        lessen=LESSEN,
        pod=socket.gethostname(),               # welke Kubernetes-pod antwoordt
        versie=os.getenv("APP_VERSIE", "lokaal")[:7],  # commit van GitHub
        tijd=datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
    )


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
