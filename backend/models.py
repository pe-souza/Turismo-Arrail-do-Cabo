from sqlalchemy import Column, Integer, String, Float, Boolean, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Passeio(Base):
    __tablename__ = "passeios"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False)
    descricao = Column(Text)
    descricao_curta = Column(String(300))
    preco = Column(Float, nullable=False)
    preco_original = Column(Float)
    duracao = Column(String(50))
    imagem = Column(String(500))
    incluso = Column(String(500))
    avaliacao = Column(Float, default=5.0)
    max_pessoas = Column(Integer, default=10)
    ativo = Column(Boolean, default=True)
    criado_em = Column(DateTime, default=datetime.utcnow)

class Combo(Base):
    __tablename__ = "combos"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(200), nullable=False)
    descricao = Column(Text)
    preco = Column(Float, nullable=False)
    preco_original = Column(Float)
    duracao = Column(String(50))
    imagem = Column(String(500))
    destaque = Column(Boolean, default=False)
    economia = Column(Float)
    ativo = Column(Boolean, default=True)
    criado_em = Column(DateTime, default=datetime.utcnow)
    
    combo_passeios = relationship("ComboPasseio", back_populates="combo")

class ComboPasseio(Base):
    __tablename__ = "combo_passeios"
    
    id = Column(Integer, primary_key=True, index=True)
    combo_id = Column(Integer, ForeignKey("combos.id"))
    passeio_id = Column(Integer, ForeignKey("passeios.id"))
    
    combo = relationship("Combo", back_populates="combo_passeios")
    passeio = relationship("Passeio")

class DataDisponivel(Base):
    __tablename__ = "datas_disponiveis"
    
    id = Column(Integer, primary_key=True, index=True)
    data = Column(Date, nullable=False)
    vagas = Column(Integer, default=20)
    ativo = Column(Boolean, default=True)

class Reserva(Base):
    __tablename__ = "reservas"
    
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(20), unique=True)
    nome_cliente = Column(String(200), nullable=False)
    email = Column(String(200))
    telefone = Column(String(20), nullable=False)
    data_passeio = Column(Date, nullable=False)
    horario = Column(String(10), default="08:30")
    adultos = Column(Integer, default=1)
    criancas = Column(Integer, default=0)
    tipo_item = Column(String(20))
    item_id = Column(Integer)
    item_nome = Column(String(200))
    valor_total = Column(Float, nullable=False)
    forma_pagamento = Column(String(20))
    status_pagamento = Column(String(20), default="pendente")
    criado_em = Column(DateTime, default=datetime.utcnow)

class Configuracao(Base):
    __tablename__ = "configuracoes"
    
    id = Column(Integer, primary_key=True, index=True)
    whatsapp_admin = Column(String(20))
    nome_empresa = Column(String(100), default="VillaMaravilha")
    desconto_pix = Column(Float, default=5)
