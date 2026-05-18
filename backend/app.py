from flask import Flask  # type: ignore
from application.config import LocalDevelopmentConfig
from application.database import db
from application.models import User
from application.security import jwt
from datetime import date
from flask_cors import CORS # type: ignore

app = None

def create_app():
    app = Flask(__name__)
    app.config.from_object(LocalDevelopmentConfig)
    db.init_app(app)
    jwt.init_app(app)
    app.app_context().push()

    CORS(app, origins=["http://localhost:5173"], supports_credentials=True,
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
         allow_headers=["Content-Type", "Authorization"])

    return app

app = create_app()

from application.routes import *

if __name__ == "__main__":
    db.create_all()
    
    if User.query.filter_by(email="pradyumna@admin.com").first() is None:
        db.session.add(User(email="pradyumna@admin.com", password="adminpassword", role="admin", full_name="admin", qualification="admin", dob=date(2006, 7, 18)))

    if User.query.filter_by(email="pradyumna@gmail.com").first() is None:
        db.session.add(User(email="pradyumna@gmail.com", password="pradyumna", full_name="marudhuri pradyumna", qualification="btech", dob=date(2006, 7, 18)))

    subject = Subject.query.filter_by(name="Mathematics").first()
    if subject is None:
        subject = Subject(name="Mathematics", description="Basic math concepts")
        db.session.add(subject)
        db.session.flush()

    chapter = Chapter.query.filter_by(name="Algebra").first()
    if chapter is None:
        chapter = Chapter(subject_id=subject.id, name="Algebra", description="Introduction to Algebra")
        db.session.add(chapter)
        db.session.flush()

    quiz = Quiz.query.filter_by(subject_id=subject.id, chapter_id=chapter.id).first()
    if quiz is None:
        quiz = Quiz(subject_id=subject.id, chapter_id=chapter.id, date_of_quiz=date.today(), time_duration="00:10", remarks="Basic Algebra Quiz")
        db.session.add(quiz)
        db.session.flush()

    question = Question.query.filter_by(question_statement="What is 2+2?").first()
    if question is None:
        question = Question(quiz_id=quiz.id, question_statement="What is 2+2?", option1="3", option2="4", option3="5", option4="6", correct_option="4")
        db.session.add(question)

    db.session.commit()
    app.run()

    

