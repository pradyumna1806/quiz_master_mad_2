from .database import db
from datetime import datetime

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key = True)
    email = db.Column(db.String, unique = True, nullable = False)
    password = db.Column(db.String, nullable = False)
    role = db.Column(db.Text, nullable = False, default = "user")
    full_name = db.Column(db.String, nullable = False)
    qualification = db.Column(db.String)
    dob = db.Column(db.Date)

    scores = db.relationship("Score", backref = "user")

class Subject(db.Model):
    __tablename__ = "subjects"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.Text)

    chapters = db.relationship("Chapter", backref = "subject")

class Chapter(db.Model):
    __tablename__ = "chapters"
    id = db.Column(db.Integer, primary_key = True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable = False)
    name = db.Column(db.String, unique = True, nullable = False)
    description = db.Column(db.Text)

    quizzes = db.relationship("Quiz", backref = "chapter")

class Quiz(db.Model):
    __tablename__ = "quizzes"
    id = db.Column(db.Integer, primary_key = True)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"), nullable = False)
    chapter_id = db.Column(db.Integer, db.ForeignKey("chapters.id"), nullable = False)
    date_of_quiz = db.Column(db.Date, nullable = False)
    time_duration = db.Column(db.String)
    remarks = db.Column(db.Text)

    questions = db.relationship("Question", backref = "quiz")
    scores = db.relationship("Score", backref = "quiz")

class Question(db.Model):
    __tablename__ = "questions"
    id = db.Column(db.Integer, primary_key = True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quizzes.id"), nullable = False)
    question_statement = db.Column(db.Text, nullable = False)
    option1 = db.Column(db.String, nullable = False)
    option2 = db.Column(db.String, nullable = False)
    option3 = db.Column(db.String)
    option4 = db.Column(db.String)
    correct_option = db.Column(db.String, nullable = False)

class Score(db.Model):
    __tablename__ = "scores"
    id = db.Column(db.Integer, primary_key = True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quizzes.id"), nullable = False)
    subject_id = db.Column(db.Integer, db.ForeignKey("subjects.id"),nullable = False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable = False)
    time_stamp_of_attempt = db.Column(db.DateTime, default = datetime.utcnow)
    total_scored = db.Column(db.Float, nullable = False)
