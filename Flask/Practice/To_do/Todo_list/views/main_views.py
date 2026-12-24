from flask import Blueprint, render_template, request, redirect
from Todo_list.models import Todo
from .. import db

bp = Blueprint("main", __name__, url_prefix="/")


@bp.route("/")
def Todo_list():
    todo_list = Todo.query.order_by(Todo.index.desc()).all()
    return render_template("/todo_list/todo_list.html", todo_list = todo_list)

@bp.route("/delete_all")
def delete_all():
    Todo.query.delete()
    db.session.commit()
    return redirect("/write")

@bp.route("/delete_all2")
def delete_all2():
    Todo.query.delete()
    db.session.commit()
    return redirect("/")


@bp.route("/delete_last_one")
def delete_last_one():
    todo = Todo.query.order_by(Todo.index.desc()).first()

    if todo:
        db.session.delete(todo)
        db.session.commit()
    return redirect("/write")

@bp.route('/content<index>/')
def Todo_content(index):
    todo = Todo.query.get(index)
    return render_template("/todo_list/todo_content.html", todo=todo)

@bp.route("/write" , methods=['GET','POST'])
def write():
    if request.method == 'POST':
        subject = request.form.get('subject')
        content = request.form.get('content')

        todo = Todo(subject=subject, content=content)
        db.session.add(todo)
        db.session.commit()
    
    todo_list = Todo.query.order_by().all()

    return render_template("/todo_list/write.html", todo_list=todo_list)


