from datetime import date, datetime, timedelta

from flask import Flask, redirect, render_template, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String, nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.String(10), nullable=False, default="medium")
    is_completed = db.Column(db.Boolean, nullable=False, default=False)
    completed_at = db.Column(db.DateTime, nullable=True)
    pomodoro_sessions = db.Column(db.Integer, nullable=False, default=0)

    def __repr__(self):
        return f"{self.sno}-{self.title}"


def ensure_schema():
    db.create_all()
    columns = {
        row[1]
        for row in db.session.execute(text("PRAGMA table_info(todo)")).fetchall()
    }
    migrations = {
        "due_date": "ALTER TABLE todo ADD COLUMN due_date DATE",
        "priority": "ALTER TABLE todo ADD COLUMN priority VARCHAR(10) NOT NULL DEFAULT 'medium'",
        "is_completed": "ALTER TABLE todo ADD COLUMN is_completed BOOLEAN NOT NULL DEFAULT 0",
        "completed_at": "ALTER TABLE todo ADD COLUMN completed_at DATETIME",
        "pomodoro_sessions": "ALTER TABLE todo ADD COLUMN pomodoro_sessions INTEGER NOT NULL DEFAULT 0",
    }
    for column, statement in migrations.items():
        if column not in columns:
            db.session.execute(text(statement))
    db.session.commit()


def parse_due_date(value):
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d").date()


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        todo = Todo(
            title=request.form["title"].strip(),
            desc=request.form["desc"].strip(),
            due_date=parse_due_date(request.form.get("due_date")),
            priority=request.form.get("priority", "medium"),
        )
        db.session.add(todo)
        db.session.commit()
        return redirect("/")

    status = request.args.get("status", "all")
    query = Todo.query
    if status == "open":
        query = query.filter_by(is_completed=False)
    elif status == "completed":
        query = query.filter_by(is_completed=True)

    allTodo = query.order_by(
        Todo.is_completed.asc(),
        Todo.due_date.asc().nullslast(),
        Todo.date_created.desc(),
    ).all()
    open_count = Todo.query.filter_by(is_completed=False).count()
    completed_count = Todo.query.filter_by(is_completed=True).count()
    return render_template(
        "index.html",
        allTodo=allTodo,
        status=status,
        open_count=open_count,
        completed_count=completed_count,
        today=date.today(),
    )


@app.route("/show")
def products():
    allTodo = Todo.query.all()
    print(allTodo)
    return "this is products page"


@app.route("/update/<int:sno>", methods=["GET", "POST"])
def update(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    if request.method == "POST":
        todo.title = request.form["title"].strip()
        todo.desc = request.form["desc"].strip()
        todo.due_date = parse_due_date(request.form.get("due_date"))
        todo.priority = request.form.get("priority", "medium")
        db.session.commit()
        return redirect("/")
    return render_template("update.html", todo=todo)


@app.route("/delete/<int:sno>", methods=["POST"])
def delete(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")


@app.route("/complete/<int:sno>", methods=["POST"])
def complete(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    todo.is_completed = not todo.is_completed
    todo.completed_at = datetime.utcnow() if todo.is_completed else None
    db.session.commit()
    return redirect(request.referrer or "/")


@app.route("/pomodoro/<int:sno>", methods=["GET", "POST"])
def pomodoro(sno):
    todo = Todo.query.filter_by(sno=sno).first_or_404()
    if request.method == "POST":
        todo.pomodoro_sessions = (todo.pomodoro_sessions or 0) + 1
        db.session.commit()
        return redirect("/pomodoro/%d?completed=1" % sno)
    return render_template(
        "pomodoro.html",
        todo=todo,
        completed=request.args.get("completed") == "1",
    )


@app.route("/analytics")
def analytics():
    allTodos = Todo.query.all()
    today = date.today()
    week_end = today + timedelta(days=7)

    total = len(allTodos)
    completed = sum(1 for todo in allTodos if todo.is_completed)
    open_count = total - completed
    overdue = sum(
        1
        for todo in allTodos
        if not todo.is_completed
        and todo.due_date
        and todo.due_date < today
    )
    due_this_week = sum(
        1
        for todo in allTodos
        if not todo.is_completed
        and todo.due_date
        and today <= todo.due_date <= week_end
    )
    pomodoro_sessions = sum(todo.pomodoro_sessions or 0 for todo in allTodos)
    completion_rate = round((completed / total) * 100) if total else 0

    priority_counts = {
        "high": sum(1 for todo in allTodos if todo.priority == "high"),
        "medium": sum(1 for todo in allTodos if todo.priority == "medium"),
        "low": sum(1 for todo in allTodos if todo.priority == "low"),
    }

    return render_template(
        "analytics.html",
        total=total,
        completed=completed,
        open_count=open_count,
        overdue=overdue,
        due_this_week=due_this_week,
        pomodoro_sessions=pomodoro_sessions,
        completion_rate=completion_rate,
        priority_counts=priority_counts,
    )


with app.app_context():
    ensure_schema()


if __name__ == "__main__":
    app.run(debug=True)
