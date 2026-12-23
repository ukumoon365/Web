from flask import Blueprint
from flask import Blueprint, render_template
from hello_project.models import Question

bp = Blueprint('questions', __name__, url_prefix='/question')


@bp.route("/list")
def Question_list():
    question_list = Question.query.order_by(Question.create_date.desc())
    return render_template("question/question_list.html", question_list=question_list)


@bp.route("/detail/<int:question_id>/")
def detail(question_id):
    question = Question.query.get_or_404(question_id)
    return render_template('question/question_detail.html', question = question)