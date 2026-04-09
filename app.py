from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:123@localhost:5433/postgres'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    level = db.Column(db.String(50), nullable=False)
    speed = db.Column(db.String(50), nullable=False)
    remaining_projects = db.Column(db.String(255))
    comment = db.Column(db.Text)
    trend = db.Column(db.String(255)) # Analiz natijasi uchun
    created_date = db.Column(db.Date, default=date.today)

@app.route('/')
def index():
    selected_date_str = request.args.get('date')
    selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date() if selected_date_str else date.today()
    students = Student.query.filter_by(created_date=selected_date).order_by(Student.id.asc()).all()
    return render_template('index.html', students=students, selected_date=selected_date.strftime('%Y-%m-%d'))

@app.route('/add', methods=['POST'])
def add():
    new_student = Student(
        full_name=request.form.get('full_name'),
        level=request.form.get('level'),
        speed=request.form.get('speed'),
        remaining_projects=request.form.get('remaining_projects'),
        comment=request.form.get('comment'),
        created_date=date.today()
    )
    db.session.add(new_student)
    db.session.commit()
    return redirect(url_for('index', date=date.today()))

@app.route('/analyze/<int:id>')
def analyze(id):
    curr = Student.query.get_or_404(id)
    # Avvalgi yozuvni qidirish (Ismi bir xil va ID si kichik bo'lgan oxirgi yozuv)
    prev = Student.query.filter(
        Student.full_name == curr.full_name,
        Student.id < curr.id
    ).order_by(Student.id.desc()).first()

    if not prev:
        curr.trend = "Tarix topilmadi"
    else:
        try:
            c_speed = int(''.join(filter(str.isdigit, curr.speed)) or 0)
            p_speed = int(''.join(filter(str.isdigit, prev.speed)) or 0)
        except:
            c_speed = p_speed = 0

        # Daraja o'zgarishini tekshirish (HTML/CSS -> JS)
        p_lvl = prev.level.lower()
        c_lvl = curr.level.lower()
        is_upgraded = ("html" in p_lvl or "css" in p_lvl) and ("js" in c_lvl or "javascript" in c_lvl)

        if is_upgraded and c_speed >= p_speed:
            curr.trend = "🚀 Juda tez: Daraja oshdi, tezlik tushmadi!"
        elif is_upgraded:
            curr.trend = "📈 Yaxshi: Daraja oshdi (JS ga o'tdi)"
        elif c_speed > p_speed:
            curr.trend = f"📈 O'sish: Tezlik {p_speed}% -> {c_speed}%"
        elif c_speed < p_speed:
            curr.trend = f"📉 Pasayish: Tezlik {p_speed}% -> {c_speed}%"
        else:
            curr.trend = "➖ O'zgarishsiz"

    db.session.commit()
    return redirect(url_for('index', date=curr.created_date))

@app.route('/edit/<int:id>', methods=['POST'])
def edit(id):
    s = Student.query.get_or_404(id)
    s.full_name, s.level, s.speed = request.form.get('full_name'), request.form.get('level'), request.form.get('speed')
    s.remaining_projects, s.comment = request.form.get('remaining_projects'), request.form.get('comment')
    db.session.commit()
    return redirect(url_for('index', date=s.created_date))

@app.route('/delete/<int:id>')
def delete(id):
    s = Student.query.get_or_404(id)
    d = s.created_date
    db.session.delete(s); db.session.commit()
    return redirect(url_for('index', date=d))

if __name__ == '__main__':
    with app.app_context(): db.create_all()
    app.run(debug=True)