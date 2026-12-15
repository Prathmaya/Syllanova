from flask import Flask, render_template, request, redirect,jsonify
from database import create_database,add_subject,get_subjects,add_chapter, get_chapters, update_status,edit_chapter,edit_subject, delete_chapter,delete_subject,get_progress, get_overall_progress,update_exam_date,get_exam_dates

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
    progress=get_progress()
    overall_progress=get_overall_progress()

    return render_template("index.html",subjects=subjects,chapters=chapters,progress=progress,overall_progress=overall_progress)

@app.route("/add_chapter",methods=["POST"])
def chapter():
    chapter_name=request.form["chapter"]
    subject_id=request.form["subject_id"]

    if chapter_name.strip():
        add_chapter(chapter_name.strip(),subject_id)

    return redirect("/")

@app.route("/update_status", methods=["POST"])
def status():
    chapter_id=request.json["chapter_id"]
    subject_id=int(request.json["subject_id"])
    new_status=request.json["status"]
    update_status(chapter_id, new_status)
    subject=next(
        (item for item in get_progress() if item[0]==subject_id),
        None
    )
    total=subject[2]
    completed=subject[3]or 0
    percentage=round(completed/total*100)if total>0 else 0
    return{"success":True,
           "subject_id":subject_id,
           "subject_percentage":percentage,
           "subject_completed":completed,
           "subject_total":total,
           "overall":get_overall_progress()}

@app.route("/edit_chapter",methods=["POST"])
def edit():
    chapter_id=request.form["chapter_id"]
    new_name=request.form["new_name"]
    if new_name.strip():
        edit_chapter(chapter_id,new_name.strip())
    return redirect("/")

@app.route("/edit_subject",methods=["POST"])
def edit_subject_r():
    subject_id=request.form["subject_id"]
    new_name=request.form["new_name"]
    if new_name.strip():
        edit_subject(subject_id,new_name.strip())
    return redirect("/")

@app.route("/delete_chapter",methods=["POST"])
def delete_chapter_r():
    chapter_id=request.form["chapter_id"]
    delete_chapter(chapter_id)
    return redirect("/")

@app.route("/delete_subject",methods=["POST"])
def delete_subject_r():
    subject_id=request.form["subject_id"]
    delete_subject(subject_id)
    return redirect("/")

@app.route("/update_exam_date",methods=["POST"])
def update_exam_date_r():
    data=request.get_json()
    subject_id=data.get("subject_id")
    exam_date=data.get("exam_date")
    update_exam_date(subject_id,exam_date)
    return jsonify({"success":True})

if __name__=="__main__":
    app.run(debug=True)
