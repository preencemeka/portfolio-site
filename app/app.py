import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import init_db, insert_message, get_messages

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-key")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("All fields are required.", "error")
            return redirect(url_for("contact"))

        try:
            insert_message(name, email, message)
            flash("Message sent successfully!", "success")
        except Exception as e:
            flash(f"Error saving message: {e}", "error")

        return redirect(url_for("contact"))

    return render_template("contact.html")

@app.route("/admin/messages")
def admin_messages():
    try:
        messages = get_messages()
        return jsonify(messages)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
