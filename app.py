from math import isfinite
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from secrets import token_hex

db = SQLAlchemy()


class Alunos(db.Model):
    __tablename__ = 'alunos'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    nota = db.Column(db.Float)
    observacao = db.Column(db.String(100), nullable=False)


def create_app(uri='sqlite:///meubanco.db'):
    app = Flask(__name__)
    app.config.update(SECRET_KEY=token_hex(32), SQLALCHEMY_DATABASE_URI=uri)
    db.init_app(app)
    with app.app_context():
        db.create_all()

    @app.get('/')
    def home():
        busca = request.args.get('q', '').strip()
        ordem = request.args.get('ordem', 'nome')
        query = db.select(Alunos)
        if ordem in ('maior', 'menor'):
            query = query.order_by(Alunos.nota.is_(None),
                                   Alunos.nota.desc() if ordem == 'maior' else Alunos.nota.asc())
        query = query.order_by(Alunos.nome, Alunos.id)
        if busca:
            query = query.where(Alunos.nome.contains(busca, autoescape=True))
        alunos = db.session.scalars(query).all()
        notas = [a.nota for a in alunos if a.nota is not None]
        media = sum(notas) / len(notas) if notas else None
        return render_template('index.html', alunos=alunos, busca=busca, media=media,
                               ordem=ordem, maior=max(notas, default=None), menor=min(notas, default=None))

    @app.route('/insere', methods=['GET', 'POST'])
    @app.route('/editar/<int:id>', methods=['GET', 'POST'])
    def formulario(id=None):
        aluno = db.get_or_404(Alunos, id) if id is not None else Alunos()
        erro = None
        if request.method == 'POST':
            nome = request.form.get('nome', '').strip()
            obs = request.form.get('observacao', '').strip()
            try:
                nota = float(request.form.get('nota', '').strip().replace(',', '.'))
            except ValueError:
                nota = None
            if not nome or len(nome) > 100 or len(obs) > 100:
                erro = 'Informe o nome e use até 100 caracteres por campo.'
            elif nota is None or not isfinite(nota) or nota < 0:
                erro = 'Informe uma nota numérica igual ou maior que zero.'
            else:
                aluno.nome, aluno.nota, aluno.observacao = nome, nota, obs
                db.session.add(aluno)
                db.session.commit()
                flash('Alterações salvas.' if id else 'Aluno cadastrado.')
                return redirect(url_for('home'))
        pagina = 'formulario_edita.html' if id else 'formulario_insere.html'
        return render_template(pagina, aluno=aluno, erro=erro), 422 if erro else 200

    @app.post('/excluir/<int:id>')
    def excluir(id):
        aluno = db.get_or_404(Alunos, id)
        db.session.delete(aluno)
        db.session.commit()
        flash('Registro excluído.')
        return redirect(url_for('home'))

    return app


if __name__ == '__main__':
    create_app().run()
