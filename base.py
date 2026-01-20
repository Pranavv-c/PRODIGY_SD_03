from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "contacts.json"


def load_contacts():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)


@app.route("/")
def index():
    contacts = load_contacts()
    return render_template("index.html", contacts=contacts)


@app.route("/add", methods=["GET", "POST"])
def add_contact():
    if request.method == "POST":
        contacts = load_contacts()
        new_contact = {
            "name": request.form["name"],
            "phone": request.form["phone"],
            "email": request.form["email"]
        }
        contacts.append(new_contact)
        save_contacts(contacts)
        return redirect(url_for("index"))
    return render_template("add.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_contact(id):
    contacts = load_contacts()
    if request.method == "POST":
        contacts[id]["name"] = request.form["name"]
        contacts[id]["phone"] = request.form["phone"]
        contacts[id]["email"] = request.form["email"]
        save_contacts(contacts)
        return redirect(url_for("index"))
    return render_template("edit.html", contact=contacts[id], id=id)


@app.route("/delete/<int:id>")
def delete_contact(id):
    contacts = load_contacts()
    contacts.pop(id)
    save_contacts(contacts)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
