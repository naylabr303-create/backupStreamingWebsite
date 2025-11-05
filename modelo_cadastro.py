from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Cadastro(Base):
    __tablename__ = 'cadastro'
    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    senha = Column(String(100), nullable=False)

class Login(Base):
    __tablename__ = 'login'
    id_usuario = Column(Integer, ForeignKey('cadastro.id_usuario'), primary_key=True)
    email = Column(String(100), nullable=False)
    senha = Column(String(100), nullable=False)

class Filmes(Base):
    __tablename__ = 'filmes'
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(150), nullable=False)
    sinopse = Column(String(500), nullable=False)
    idioma = Column(String(50), nullable=False)
    classificacao = Column(String(20), nullable=False)
    genero = Column(String(50), nullable=False)
    duracao = Column(String(10), nullable=False)
    video = Column(String(255), nullable=False)

class Assinatura(Base):
    __tablename__ = 'assinatura'
    id = Column(Integer, primary_key=True, autoincrement=True)
    tipo = Column(String(50), nullable=False)
    valor = Column(Float, nullable=False)
    data_inicio = Column(Date, nullable=False)
    id_usuario = Column(Integer, ForeignKey('cadastro.id_usuario'), nullable=False)
