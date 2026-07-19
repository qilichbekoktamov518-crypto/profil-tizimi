import json
import os
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

FAYL_NOMI = "profil.json"

def malumotni_yuklash():
    if os.path.exists(FAYL_NOMI):
        with open(FAYL_NOMI, "r", encoding="utf-8") as fayl:
            try:
                return json.load(fayl)
            except json.JSONDecodeError:
                return {}
    return {}

def malumotni_saqlash(data):
    with open(FAYL_NOMI, "w", encoding="utf-8") as fayl:
        json.dump(data, fayl, indent=4, ensure_ascii=False)

user_data = malumotni_yuklash()

@app.route("/", methods=["GET", "POST"])
def index():
    global user_data
    if request.method == "POST":
        user_data = {
            "ism": request.form.get("ism"),
            "mobile": request.form.get("mobile"),
            "bio": request.form.get("bio"),
            "username": request.form.get("username"),
            "birthday": request.form.get("birthday")
        }

        malumotni_saqlash(user_data)
        return redirect(url_for("profile"))
    
    return render_template("index.html")

@app.route("/profile")
def profile():
    global user_data

    user_data = malumotni_yuklash()
    return render_template("kirish.html", user=user_data)

if __name__ == "__main__":
    app.run(debug=True)
