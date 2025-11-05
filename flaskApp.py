from flask import Flask, jsonify
from flask_cors import CORS
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from cadastro import Cadastro, Login, Filmes, Assinatura  # importa suas classes
import os
from dotenv import load_dotenv

# Carrega variáveis do .env (onde está sua DATABASE_URL)
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Configuração do Flask
app = Flask(__name__)
CORS(app)

# Conexão com o banco de dados
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

# ---------------- ROTAS ---------------- #

# Rota para listar usuários cadastrados
@app.route("/cadastro", methods=["GET"])
def listar_cadastros():
    session = Session()
    usuarios = session.query(Cadastro).all()
    resultado = [
        {"id_usuario": u.id_usuario, "nome": u.nome, "email": u.email, "senha": u.senha}
        for u in usuarios
    ]
    session.close()
    return jsonify(resultado)


# Rota para listar logins
@app.route("/login", methods=["GET"])
def listar_logins():
    session = Session()
    logins = session.query(Login).all()
    resultado = [
        {"id_usuario": l.id_usuario, "email": l.email, "senha": l.senha}
        for l in logins
    ]
    session.close()
    return jsonify(resultado)


# Rota para listar filmes
@app.route("/filmes", methods=["GET"])
def listar_filmes():
    session = Session()
    filmes = session.query(Filmes).all()
    resultado = [
        {
            "id": f.id,
            "nome": f.nome,
            "sinopse": f.sinopse,
            "idioma": f.idioma,
            "classificacao": f.classificacao,
            "genero": f.genero,
            "duracao": f.duracao,
            "video": f.video,
        }
        for f in filmes
    ]
    session.close()
    return jsonify(resultado)


# Rota para listar assinaturas
@app.route("/assinaturas", methods=["GET"])
def listar_assinaturas():
    session = Session()
    assinaturas = session.query(Assinatura).all()
    resultado = [
        {
            "id": a.id,
            "tipo": a.tipo,
            "valor": a.valor,
            "data_inicio": a.data_inicio.strftime("%Y-%m-%d"),
            "id_usuario": a.id_usuario,
        }
        for a in assinaturas
    ]
    session.close()
    return jsonify(resultado)


# ---------------- MAIN ---------------- #
if __name__ == "__main__":
    app.run(debug=True)
