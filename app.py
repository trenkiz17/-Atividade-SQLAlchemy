from flask import Flask, request, redirect, url_for, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'minhachavesecretaesupersegura'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///meubanco.db'

db = SQLAlchemy(app)

class Alunos(db.Model):
    __tablename__ = 'alunos'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    nota = db.Column(db.Float)
    observacao = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

# READ
@app.route('/')
def home():
    alunos = Alunos.query.all()
    return render_template('index.html', alunos=alunos)

# CREATE
@app.route('/insere', methods=['GET', 'POST'])
def insere_aluno():
    if request.method == 'POST':
        aluno = Alunos(
            nome=request.form['nome'],
            nota=float(request.form['nota']),
            observacao=request.form['observacao']
        )

        db.session.add(aluno)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('formulario_insere.html')


# UPDATE
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    aluno = Alunos.query.get_or_404(id)

    if request.method == 'POST':

        aluno.nome = request.form['nome']
        aluno.nota = float(request.form['nota'])
        aluno.observacao = request.form['observacao']

        db.session.commit()

        return redirect(url_for('home'))

    return render_template('formulario_edita.html', aluno=aluno)


# DELETE
@app.route('/excluir/<int:id>')
def excluir(id):

    aluno = Alunos.query.get_or_404(id)

    db.session.delete(aluno)
    db.session.commit()

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)
