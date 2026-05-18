from flask import current_app as app, jsonify, request, abort #type: ignore
from .models import *
from flask_jwt_extended import create_access_token, current_user, jwt_required #type: ignore
from .database import db
from datetime import datetime
from functools import wraps
from sqlalchemy import func #type: ignore
from flask_cors import cross_origin #type: ignore
from flask import make_response #type: ignore
from flask_cors import cross_origin #type: ignore


def role_required(required_role):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            if request.method == 'OPTIONS':
                response = make_response('', 200)
                response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
                response.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
                response.headers["Access-Control-Allow-Methods"] = "GET,POST,PUT,DELETE,OPTIONS"
                return response

            @jwt_required()
            @wraps(fn)
            def inner(*args, **kwargs):
                if not current_user or current_user.role != required_role:
                    response = jsonify(message="You are not authorised")
                    response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
                    return response
                return fn(*args, **kwargs)

            return inner(*args, **kwargs)

        return decorator
    return wrapper

# =============== common apis for admin and user =======================

@app.route("/api/login", methods=["POST"])
def login():
    email = request.json.get("email", None)
    password = request.json.get("password", None)

    user = User.query.filter_by(email=email).one_or_none()
    if not user or not user.password == password:
        return jsonify(message = "Wrong username or password"), 400

    role = user.role
    access_token = create_access_token(identity=user)
    login_object = {
        "name" : user.full_name,
        "role" : role,
        "access_token" : access_token
    }
    return jsonify(login_object)


@app.route("/api/dashboard")
@jwt_required()
def dashboard():
    if current_user.role == "admin":
        subjects = Subject.query.all()
        subjects_json = {}
        for subject in subjects:
            chapters_list = []
            chapters = subject.chapters
            for chapter in chapters:
                chapter_info = {
                    "chapter_id": chapter.id,
                    "chapter_name": chapter.name,
                    "description": chapter.description,
                    "no_of_quizzes": len(chapter.quizzes)
                }
                chapters_list.append(chapter_info)
            subjects_json[subject.name] = {
                "subject_id": subject.id,
                "chapters": chapters_list
            }
        subjects_json["role"] = current_user.role
        return jsonify(subjects_json)

    else:
        user = User.query.get(current_user.id)
        user_json = {
            "id": user.id,
            "name": user.full_name,
            "email": user.email,
            "password": user.password,
            "qualification": user.qualification,
            "dob": user.dob,
            "role": user.role
        }

        subjects = Subject.query.all()
        subjects_json = []
        for subject in subjects:
            sub_dict = {
                "subject_id": subject.id,
                "name": subject.name,
                "description": subject.description
            }
            subjects_json.append(sub_dict)

        user_object = {
            "role": current_user.role,
            "subjects": subjects_json,
            "user_details": user_json
        }
        return jsonify(user_object)
    

# ========================= user api endpoints ============================

@app.route("/api/register", methods = ["POST"])
def register():
    try:
        email = request.json["email"]
        password = request.json["password"]
        full_name = request.json["full_name"]
        qualification = request.json["qualification"]
        dob_str = request.json["dob"]

        if not email or not password or not full_name or not qualification or not dob_str:
            return jsonify(message="All fields are required and cannot be empty!"), 400

        dob = datetime.strptime(dob_str, "%Y-%m-%d").date()

    except KeyError as e:
        return jsonify(message=f"Missing required field: {e.args[0]}"), 400
    except ValueError:
        return jsonify(message="Date of birth must be in the format YYYY-MM-DD !"), 400
    except Exception as e:
        return jsonify(message=f"Invalid request data: {str(e)}"), 400
    
    user = User.query.filter_by(email=email).first()
    if user:
        return jsonify(message = "User already exists"), 400 
    else:
        user = User(email=email, password=password, full_name=full_name, qualification=qualification, dob=dob)
    
    db.session.add(user)
    db.session.commit()
    return jsonify(message = "Registration successful! Login to continue")


@app.route("/api/user_quizzes/<subject_id>", methods = ["GET", "POST"])
@role_required("user")
def quizzes(subject_id):
    quizzes = Quiz.query.filter_by(subject_id = subject_id)
    subject = Subject.query.get(subject_id)
    quizzes_json = []
    for quiz in quizzes:
        quiz_dict = {}
        quiz_dict["quiz_id"] = quiz.id
        quiz_dict["chapter_id"] = quiz.chapter_id
        chapter = Chapter.query.get(quiz.chapter_id)
        quiz_dict["chapter_name"] = chapter.name
        quiz_dict["date"] = quiz.date_of_quiz.strftime("%d-%m-%Y")
        quiz_dict["duration"] = quiz.time_duration
        quiz_dict["remarks"] = quiz.remarks
        quiz_dict["no_of_questions"] = len(quiz.questions)
        quizzes_json.append(quiz_dict)
    quizzes_object = {
        "subject" : subject.name,
        "quizzes" : quizzes_json
    }
    return jsonify(quizzes_object)


@app.route("/api/view_quiz/<quiz_id>", methods = ["GET"])
@role_required("user")
def view_quiz(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    quiz_json = {}
    quiz_json["quiz_id"] = quiz.id
    quiz_json["subject_id"] = quiz.subject_id
    subject = Subject.query.get(quiz.subject_id)
    quiz_json["subject_name"] = subject.name
    quiz_json["chapter_id"] = quiz.chapter_id
    chapter = Chapter.query.get(quiz.chapter_id)
    quiz_json["chapter_name"] = chapter.name
    quiz_json["date"] = quiz.date_of_quiz.strftime("%d-%m-%Y")
    quiz_json["duration"] = quiz.time_duration
    quiz_json["remarks"] = quiz.remarks
    quiz_json["no_of_questions"] = len(quiz.questions)
    return jsonify(quiz_json)


@app.route("/api/attempt_quiz/<int:quiz_id>", methods=["GET"])
@role_required("user")
def get_quiz_questions(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify({"message": "Quiz not found"}), 404

    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    question_data = []
    for question in questions:
        question_data.append({
            "id": question.id,
            "question_statement": question.question_statement,
            "option1": question.option1,
            "option2": question.option2,
            "option3": question.option3,
            "option4": question.option4
        })

    return jsonify({
        "quiz_id": quiz.id,
        "duration": quiz.time_duration,
        "questions": question_data
    }), 200


@app.route("/api/submit_quiz/<int:quiz_id>", methods=["POST"])
@role_required("user")
def submit_quiz(quiz_id):
    user_id = current_user.id
    data = request.get_json()
    user_answers = data.get("answers", {})

    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify(message = "Quiz not found"), 404

    questions = Question.query.filter_by(quiz_id=quiz_id).all()
    score = 0
    total = len(questions)

    for question in questions:
        correct_answer = question.correct_option.strip().lower()
        selected_key = user_answers.get(str(question.id))

        if not selected_key:
            continue

        selected_option = getattr(question, selected_key, "").strip().lower()
        if selected_option == correct_answer:
            score += 1

    score_entry = Score(
        quiz_id=quiz_id,
        subject_id=quiz.subject_id,
        user_id=user_id,
        time_stamp_of_attempt=datetime.now(),
        total_scored=(score/len(questions))*100
    )
    db.session.add(score_entry)
    db.session.commit()

    return jsonify({
        "message": "Quiz submitted successfully",
        "score": score,
        "total": total
    }), 200


@app.route("/api/scores", methods = ["GET"])
@role_required("user")
def scores():
    user = User.query.get(current_user.id)
    scores = user.scores
    scores_json = []
    for score in scores:
        score_dict = {}
        no_of_questions = len((Quiz.query.get(score.quiz_id)).questions)
        score_dict["score_id"] = score.id
        score_dict["quiz_id"] = score.quiz_id
        quiz = Quiz.query.get(score.quiz_id)
        subject = Subject.query.get(quiz.subject_id)
        chapter = Chapter.query.get(quiz.chapter_id)
        score_dict["subject_name"] = subject.name
        score_dict["chapter_name"] = chapter.name
        score_dict["user_id"] = score.user_id
        score_dict["time_stamp_of_attempt"] = score.time_stamp_of_attempt
        score_dict["total_score"] = score.total_scored
        score_dict["no_of_questions"] = no_of_questions
        scores_json.append(score_dict)
    
    return jsonify(scores_json)


@app.route("/api/user_summary", methods = ["GET"])
@role_required("user")
def user_summary():
    user = User.query.get(current_user.id)
    scores = user.scores
    summary = []
    subject_wise = {}
    month_wise = {}
    for score in scores:
        subject = Subject.query.get(score.subject_id)
        if subject.name not in subject_wise:
            subject_wise[f"{subject.name}"] = 1
        else:
            subject_wise[f"{subject.name}"] += 1

        month = (score.time_stamp_of_attempt).month
        if month not in month_wise:
            month_wise[month] = 1
        else:
            month_wise[month] += 1
        
    summary.append(subject_wise)
    summary.append(month_wise)

    return jsonify(summary)


# ====================== admin api endpoints =============================\


@app.route("/api/admin_search", methods = ["GET", "POST"])
@role_required("admin")
def admin_search():
    subjects = Subject.query.all()
    subjects_json = {}
    for subject in subjects:
        chapters_list = []
        chapters = subject.chapters
        for chapter in chapters:
            chapter_info = {
                "chapter_id": chapter.id,
                "chapter_name": chapter.name,
                "description": chapter.description,
                "no_of_quizzes": len(chapter.quizzes)
            }
            chapters_list.append(chapter_info)
        subjects_json[subject.name] = {
            "subject_id": subject.id,
            "chapters": chapters_list
        }

    all_quizzes = Quiz.query.order_by(Quiz.id).all()
    quizzes_json = []
    for quiz in all_quizzes:
        chapter = Chapter.query.get(quiz.chapter_id)
        subject = Subject.query.get(quiz.subject_id)
        question_list = []
        questions = quiz.questions
        for question in questions:
            ques_dict = ques_to_dict(question)
            question_list.append(ques_dict)
        quiz_dict = {
            "subject_name" : subject.name,
            "chapter_name" : chapter.name,
            "quiz_id" : quiz.id,
            "questions" : question_list
        }
        quizzes_json.append(quiz_dict)

    users = User.query.all()
    user_scores_json = []
    for user in users:
        scores = user.scores
        scores_json = []
        for score in scores:
            score_dict = {}
            no_of_questions = len((Quiz.query.get(score.quiz_id)).questions)
            score_dict["score_id"] = score.id
            score_dict["quiz_id"] = score.quiz_id
            quiz = Quiz.query.get(score.quiz_id)
            subject = Subject.query.get(quiz.subject_id)
            chapter = Chapter.query.get(quiz.chapter_id)
            score_dict["subject_name"] = subject.name
            score_dict["chapter_name"] = chapter.name
            score_dict["user_id"] = score.user_id
            score_dict["time_stamp_of_attempt"] = score.time_stamp_of_attempt
            score_dict["total_score"] = score.total_scored
            score_dict["no_of_questions"] = no_of_questions
            scores_json.append(score_dict)
        user_dict = {
            "user_id" : user.id,
            "user_name" : user.full_name,
            "scores" : scores_json
        }
        user_scores_json.append(user_dict)

    admin_object = {
        "role" : current_user.role,
        "subjects" : subjects_json,
        "quizzes" : quizzes_json,
        "users" : user_scores_json
    }

    return jsonify(admin_object)


@app.route("/api/new_subject", methods = ["GET", "POST"])
@role_required("admin")
def new_subject():
    sub_name = request.json.get("name", None)
    description = request.json.get("description", None)
    
    subject = Subject.query.filter_by(name=sub_name).first()
    if subject:
        return jsonify(message = "Subject already exists!"), 400
    else:
        subject = Subject(
            name = sub_name,
            description = description
            )
    db.session.add(subject)
    db.session.commit()
    return jsonify(message = "Subject added successfully")


@app.route("/api/delete_subject/<int:subject_id>", methods=["DELETE"])
@role_required("admin")
def delete_subject(subject_id):
    subject = Subject.query.get(subject_id)

    if not subject:
        return jsonify(message="Subject not found"), 404

    for chapter in subject.chapters:
        for quiz in chapter.quizzes:
            Score.query.filter_by(quiz_id=quiz.id).delete()
            Question.query.filter_by(quiz_id=quiz.id).delete()
            db.session.delete(quiz)
        db.session.delete(chapter)

    db.session.delete(subject)
    db.session.commit()

    return jsonify(message="Subject and all related data deleted successfully"), 200



@app.route("/api/new_chapter/<subject_id>", methods = ["GET", "POST"])
@role_required("admin")
def new_chapter(subject_id):
    name = request.json.get("name", None)
    description = request.json.get("description", None)
    
    chapter = Chapter.query.filter_by(subject_id = subject_id, name = name).first()
    if chapter:
        return jsonify(message = "Chapter already exists!"), 400
    else:
        chapter = Chapter(
            name = name,
            description = description,
            subject_id = subject_id
            )
    db.session.add(chapter)
    db.session.commit()
    return jsonify(message = "Chapter added successfully")


@app.route("/api/edit_chapter/<chapter_name>", methods=["GET", "PUT"])
@role_required("admin")
def get_chapter(chapter_name):
    if request.method == "GET":
        chapter = Chapter.query.filter_by(name=chapter_name).first()
        if not chapter:
            return jsonify(message="Chapter not found"), 404

        return jsonify({
            "id": chapter.id,
            "name": chapter.name,
            "description": chapter.description,
            "subject_id": chapter.subject_id
        })
    else:
        chapter = Chapter.query.filter_by(name=chapter_name).first()  # <-- FIXED
        if not chapter:
            return jsonify(message="Chapter not found"), 404

        data = request.json
        new_name = data.get("name", chapter.name)
        new_description = data.get("description", chapter.description)

        if new_name != chapter.name:
            existing = Chapter.query.filter_by(name=new_name).first()
            if existing:
                return jsonify(message="Chapter name already exists"), 400

        chapter.name = new_name
        chapter.description = new_description

        db.session.commit()
        return jsonify(message="Chapter updated successfully")


@app.route("/api/delete_chapter/<chapter_name>", methods=["DELETE"])
@role_required("admin")
def delete_chapter(chapter_name):
    chapter = Chapter.query.filter_by(name=chapter_name).first()
    if not chapter:
        return jsonify(message="Chapter not found"), 404

    quizzes = Quiz.query.filter_by(chapter_id=chapter.id).all()
    for quiz in quizzes:
        Score.query.filter_by(quiz_id=quiz.id).delete()
        Question.query.filter_by(quiz_id=quiz.id).delete()
        db.session.delete(quiz)

    db.session.delete(chapter)
    db.session.commit()
    return jsonify(message="Chapter and related data deleted successfully"), 200


@app.route("/api/new_quiz", methods = ["GET", "POST"])
@role_required("admin")
def new_quiz():
    if (request.method == "GET"):
        subjects = Subject.query.all()
        chapters = Chapter.query.all()
        new_quiz_object = {}
        subjects_json = []
        for subject in subjects:
            subject_dict = {
                "id" : subject.id,
                "name" : subject.name
            }
            subjects_json.append(subject_dict)
        chapters_json = []
        for chapter in chapters:
            chapter_dict = {
                "id" : chapter.id,
                "name" : chapter.name,
                "subject_id" : chapter.subject_id
            }
            chapters_json.append(chapter_dict)

        new_quiz_object = {
            "subjects" : subjects_json,
            "chapters" : chapters_json
        }

        return jsonify(new_quiz_object)
    else:
        subject_id = request.json.get("subject_id", None)
        chapter_id = request.json.get("chapter_id", None)
        date_of_quiz = datetime.strptime(request.json["date_of_quiz"], "%Y-%m-%d").date()
        time_duration = request.json.get("time_duration", None)
        remarks = request.json.get("remarks", None)

        quiz = Quiz(
            subject_id = subject_id,
            chapter_id = chapter_id,
            date_of_quiz = date_of_quiz,
            time_duration = time_duration,
            remarks = remarks
        )
        
        db.session.add(quiz)
        db.session.commit()
        return jsonify(message = "Quiz added successfully!")
    

@app.route("/api/delete_quiz/<int:quiz_id>", methods=["DELETE"])
@role_required("admin")
def delete_quiz(quiz_id):
    quiz = Quiz.query.get(quiz_id)
    if not quiz:
        return jsonify(message="Quiz not found."), 404
    
    Question.query.filter_by(quiz_id=quiz_id).delete()

    db.session.delete(quiz)
    db.session.commit()
    return jsonify(message="Quiz and its questions deleted successfully.")


@app.route("/api/new_question/<quiz_id>", methods = ["GET", "POST"])
@role_required("admin")
def new_question(quiz_id):
    question_statement = request.json.get("question_statement", None)
    option1 = request.json.get("option1", None)
    option2 = request.json.get("option2", None)
    option3 = request.json.get("option3", None)
    option4 = request.json.get("option4", None)
    correct_option = request.json.get("correct_option", None)

    question = Question(
        question_statement = question_statement,
        option1 = option1,
        option2 = option2,
        option3 = option3,
        option4 = option4,
        correct_option = correct_option,
        quiz_id = quiz_id
    )

    db.session.add(question)
    db.session.commit()
    
    return jsonify(message = "Question added successfully!")


@app.route("/api/edit_question/<question_id>", methods=["GET", "PUT"])
@role_required("admin")
def edit_question(question_id):
    question = Question.query.filter_by(id=question_id).first()
    if not question:
        return jsonify(message="Question not found."), 404

    if request.method == "GET":
        return jsonify({
            "question_statement": question.question_statement,
            "option1": question.option1,
            "option2": question.option2,
            "option3": question.option3,
            "option4": question.option4,
            "correct_option": question.correct_option
        })

    if request.method == "PUT":
        data = request.get_json()
        question.question_statement = data.get("question_statement", question.question_statement)
        question.option1 = data.get("option1", question.option1)
        question.option2 = data.get("option2", question.option2)
        question.option3 = data.get("option3", question.option3)
        question.option4 = data.get("option4", question.option4)
        question.correct_option = data.get("correct_option", question.correct_option)

        db.session.commit()
        return jsonify(message="Question updated successfully.")


@app.route("/api/delete_question/<int:question_id>", methods=["DELETE"])
@role_required("admin")
def delete_question(question_id):
    from application.models import Question 
    question = Question.query.get(question_id)
    if not question:
        return jsonify({"message": "Question not found."}), 404

    db.session.delete(question)
    db.session.commit()
    return jsonify({"message": "Question deleted successfully."}), 200


def ques_to_dict(ques):
    ques_dict = {}
    ques_dict["question_id"] = ques.id
    ques_dict["quiz_id"] = ques.quiz_id
    ques_dict["question_statement"] = ques.question_statement
    ques_dict["option1"] = ques.option1
    ques_dict["option2"] = ques.option2
    ques_dict["option3"] = ques.option3
    ques_dict["option4"] = ques.option4
    ques_dict["correct_option"] = ques.correct_option
    return ques_dict

@app.route("/api/quizzes", methods = ["GET", "POST"])
@role_required("admin")
def all_quizzes():
    all_quizzes = Quiz.query.order_by(Quiz.id).all()
    quizzes_json = {}
    for quiz in all_quizzes:
        chapter = Chapter.query.get(quiz.chapter_id)
        subject = Subject.query.get(quiz.subject_id)
        question_list = []
        questions = quiz.questions
        for question in questions:
            ques_dict = ques_to_dict(question)
            question_list.append(ques_dict)
        quizzes_json[f"{subject.name}/{chapter.name}/{quiz.id}"] = question_list
    
    return jsonify(quizzes_json)


@app.route("/api/admin_summary", methods = ["GET", "POST"])
@role_required("admin")
def admin_summary():
    user_summary = {}
    top_scores = {}

    subquery = db.session.query(
        Score.subject_id,
        func.max(Score.total_scored).label('max_score')
    ).group_by(Score.subject_id).subquery()

    results = db.session.query(
        Subject.name,
        subquery.c.max_score
    ).join(subquery, Subject.id == subquery.c.subject_id).all()

    for subject_name, top_score_value in results:
        top_scores[subject_name] = top_score_value

    user_summary["subject_top_scores"] = top_scores

    subject_attempts = {}

    results = db.session.query(
        Subject.name,
        func.count(Score.id)
    ).join(Score, Subject.id == Score.subject_id)\
     .group_by(Subject.name)\
     .all()

    for subject_name, attempts_count in results:
        subject_attempts[subject_name] = attempts_count

    user_summary["subject_attempts"] = subject_attempts

    return jsonify(user_summary)




        
    

