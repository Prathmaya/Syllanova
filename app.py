from flask import Flask, render_template, request, redirect
from database import create_database, add_subject, get_subjects

app=Flask(__name__)
create_database()

@app.route("/", methods=["GET","POST"])
def home():
    if request.method=="POST":
        subject_name=request.form["subject"]

        if subject_name.strip():
            add_subject(subject_name.strip())
        return redirect("/")
    subjects=get_subjects()

    return render_template("index.html",subjects=subjects)

if __name__=="__main__":
    app.run(debug=True)
