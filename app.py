from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

print_requests = []

@app.route("/")
def user_page():
    return render_template("user.html")

@app.route("/upload", methods=["POST"])
def upload():
    files = request.files.getlist("file")
    color = request.form.get("color")
    name = request.form.get("name")

    saved_files = []
    for file in files:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)
        saved_files.append(file.filename)

    print_requests.append({
        "name": name,
        "files": saved_files,
        "color": color,
        "status": "Pending"
    })

    return "✅ Print request sent successfully"

@app.route("/admin")
def admin():
    return render_template("admin.html", requests=print_requests)

@app.route("/accept/<int:index>")
def accept(index):
    print_requests[index]["status"] = "Accepted"
    return redirect(url_for("admin"))

@app.route("/reject/<int:index>")
def reject(index):
    print_requests[index]["status"] = "Rejected"
    return redirect(url_for("admin"))

@app.route("/print/<int:index>")
def print_job(index):
    print("Printing files:", print_requests[index]["files"])
    return redirect(url_for("admin"))

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    app.run(host="0.0.0.0", port=5000)
