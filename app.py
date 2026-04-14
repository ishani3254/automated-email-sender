from flask import Flask, render_template, request, jsonify
import smtplib
import csv
import io
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import SENDER_EMAIL, APP_PASSWORD

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_emails():
    subject = request.form.get("subject")
    body    = request.form.get("body")
    file    = request.files.get("csvfile")

    if not file:
        return jsonify({"status": "error", "message": "No CSV file uploaded"})

    stream   = io.StringIO(file.stream.read().decode("UTF-8"))
    reader   = csv.DictReader(stream)
    contacts = list(reader)

    results = []

    for contact in contacts:
        name  = contact.get("name", "Friend")
        email = contact.get("email", "")

        personalized_body = body.replace("{{name}}", name)

        try:
            msg = MIMEMultipart()
            msg["From"]    = SENDER_EMAIL
            msg["To"]      = email
            msg["Subject"] = subject
            msg.attach(MIMEText(personalized_body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(SENDER_EMAIL, APP_PASSWORD)
            server.sendmail(SENDER_EMAIL, email, msg.as_string())
            server.quit()

            results.append({"email": email, "status": "✅ Sent"})

        except Exception as e:
            results.append({"email": email, "status": f"❌ Failed: {str(e)}"})

    return jsonify({"status": "done", "results": results})

if __name__ == "__main__":
    app.run(debug=True)