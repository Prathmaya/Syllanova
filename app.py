from flask import Flask, render_template, request, redirect
from database import create_database,add_subject,get_subjects,add_chapter, get_chapters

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
    chapters=get_chapters()

    return render_template("index.html",subjects=subjects,chapters=chapters)

@app.route("/add_chapter",methods=["POST"])
def chapter():
    chapter_name=request.form["chapter"]
    subject_id=request.form["subject_id"]

    if chapter_name.strip():
        add_chapter(chapter_name.strip(),subject_id)

    return redirect("/")

if __name__=="__main__":
    app.run(debug=True)
