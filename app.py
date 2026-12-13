import json, os, re
from flask import Flask, request, render_template_string

app = Flask(__name__)
app.config["DATA_FILE"] = os.environ.get("DATA_FILE", "submissions.json")

URL_RE = re.compile(r"^https?://[^\s/$.?#][^\s]*\.[^\s]+$", re.IGNORECASE)

def validate_submission(data):
    errors = []
    if not data.get("student_name", "").strip():
        errors.append("Student name is required")
    if not data.get("registration_number", "").strip():
        errors.append("Registration number is required")
    if not data.get("assignment_title", "").strip():
        errors.append("Assignment title is required")
    url = data.get("submission_url", "").strip()
    if not url:
        errors.append("Submission URL is required")
    elif not URL_RE.match(url):
        errors.append("Submission URL is invalid")
    return errors

def load_submissions():
    path = app.config["DATA_FILE"]
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return json.load(f)

def save_submission(data):
    items = load_submissions()
    items.append(data)
    with open(app.config["DATA_FILE"], "w") as f:
        json.dump(items, f, indent=2)

PAGE = """<!doctype html><title>Assignment Submission Portal</title>
<h1>Assignment Submission Portal</h1>
{% for e in errors %}<p style="color:red">{{ e }}</p>{% endfor %}
{% if message %}<p style="color:green">{{ message }}</p>{% endif %}
<form method="post" action="/submit">
Name: <input name="student_name"><br>
Reg No: <input name="registration_number"><br>
Title: <input name="assignment_title"><br>
URL: <input name="submission_url"><br>
<button>Submit</button></form>
<h2>Saved submissions</h2>
<ul>{% for s in submissions %}<li>{{ s.student_name }} ({{ s.registration_number }}) - {{ s.assignment_title }} - {{ s.submission_url }}</li>{% endfor %}</ul>"""

@app.route("/")
def index():
    return render_template_string(PAGE, errors=[], message=None, submissions=load_submissions())

@app.route("/submit", methods=["POST"])
def submit():
    data = {k: request.form.get(k, "") for k in
            ("student_name", "registration_number", "assignment_title", "submission_url")}
    errors = validate_submission(data)
    if errors:
        return render_template_string(PAGE, errors=errors, message=None,
                                      submissions=load_submissions()), 400
    save_submission(data)
    return render_template_string(PAGE, errors=[], message="Submission saved successfully",
                                  submissions=load_submissions()), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
