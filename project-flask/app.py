from flask import Flask, redirect, render_template, request

app = Flask(__name__)
tasks = []


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/about")
def about():
    return "<h1>About</h1><p>Study & Assignment Tracker - Buildathon 2</p><a href='/'>Home</a>"


@app.route("/subject/<name>")
def subject(name):
    return f"<h1>Subject: {name} 📚</h1><a href='/'>Home</a>"


@app.route("/add", methods=["POST"])
def add_task():
    subject_name = request.form.get("subject", "").strip()
    topic = request.form.get("topic", "").strip()
    status = request.form.get("status", "Pending").strip()
    if subject_name and topic:
        tasks.append({
            "subject": subject_name,
            "topic": topic,
            "status": status
        })
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, port=8000)