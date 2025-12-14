from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date, datetime
import os

from database import engine, get_db, Base
from models import Passeio, Combo, ComboPasseio, Reserva, DataDisponivel, Configuracao
from schemas import (
    PasseioCreate, PasseioResponse, PasseioUpdate,
    ComboCreate, ComboResponse, ComboUpdate,
    ReservaCreate, ReservaResponse,
    DataDisponivelCreate, DataDisponivelResponse,
    ConfiguracaoUpdate
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="VillaMaravilha - Passeios Turísticos", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/passeios", response_class=HTMLResponse)
async def passeios_page():
    with open("static/passeios.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/combos", response_class=HTMLResponse)
async def combos_page():
    with open("static/combos.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/agendar", response_class=HTMLResponse)
async def agendar_page():
    with open("static/agendar.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/pagamento", response_class=HTMLResponse)
async def pagamento_page():
    with open("static/pagamento.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/confirmacao", response_class=HTMLResponse)
async def confirmacao_page():
    with open("static/confirmacao.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/admin", response_class=HTMLResponse)
async def admin_page():
    with open("static/admin.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/passeios", response_model=List[PasseioResponse])
def listar_passeios(db: Session = Depends(get_db)):
    return db.query(Passeio).filter(Passeio.ativo == True).all()

@app.get("/api/passeios/{passeio_id}", response_model=PasseioResponse)
def obter_passeio(passeio_id: int, db: Session = Depends(get_db)):
    passeio = db.query(Passeio).filter(Passeio.id == passeio_id).first()
    if not passeio:
        raise HTTPException(status_code=404, detail="Passeio não encontrado")
    return passeio

@app.post("/api/passeios", response_model=PasseioResponse)
def criar_passeio(passeio: PasseioCreate, db: Session = Depends(get_db)):
    db_passeio = Passeio(**passeio.dict())
    db.add(db_passeio)
    db.commit()
    db.refresh(db_passeio)
    return db_passeio

@app.put("/api/passeios/{passeio_id}", response_model=PasseioResponse)
def atualizar_passeio(passeio_id: int, passeio: PasseioUpdate, db: Session = Depends(get_db)):
    db_passeio = db.query(Passeio).filter(Passeio.id == passeio_id).first()
    if not db_passeio:
        raise HTTPException(status_code=404, detail="Passeio não encontrado")
    for key, value in passeio.dict(exclude_unset=True).items():
        setattr(db_passeio, key, value)
    db.commit()
    db.refresh(db_passeio)
    return db_passeio

@app.delete("/api/passeios/{passeio_id}")
def deletar_passeio(passeio_id: int, db: Session = Depends(get_db)):
    db_passeio = db.query(Passeio).filter(Passeio.id == passeio_id).first()
    if not db_passeio:
        raise HTTPException(status_code=404, detail="Passeio não encontrado")
    db_passeio.ativo = False
    db.commit()
    return {"message": "Passeio removido com sucesso"}

@app.get("/api/combos", response_model=List[ComboResponse])
def listar_combos(db: Session = Depends(get_db)):
    combos = db.query(Combo).filter(Combo.ativo == True).all()
    for combo in combos:
        combo.passeios = [cp.passeio for cp in combo.combo_passeios]
    return combos

@app.get("/api/combos/{combo_id}", response_model=ComboResponse)
def obter_combo(combo_id: int, db: Session = Depends(get_db)):
    combo = db.query(Combo).filter(Combo.id == combo_id).first()
    if not combo:
        raise HTTPException(status_code=404, detail="Combo não encontrado")
    combo.passeios = [cp.passeio for cp in combo.combo_passeios]
    return combo

@app.post("/api/combos", response_model=ComboResponse)
def criar_combo(combo: ComboCreate, db: Session = Depends(get_db)):
    passeio_ids = combo.passeio_ids
    combo_data = combo.dict(exclude={"passeio_ids"})
    db_combo = Combo(**combo_data)
    db.add(db_combo)
    db.commit()
    db.refresh(db_combo)
    
    for passeio_id in passeio_ids:
        combo_passeio = ComboPasseio(combo_id=db_combo.id, passeio_id=passeio_id)
        db.add(combo_passeio)
    db.commit()
    
    db_combo.passeios = [cp.passeio for cp in db_combo.combo_passeios]
    return db_combo

@app.put("/api/combos/{combo_id}", response_model=ComboResponse)
def atualizar_combo(combo_id: int, combo: ComboUpdate, db: Session = Depends(get_db)):
    db_combo = db.query(Combo).filter(Combo.id == combo_id).first()
    if not db_combo:
        raise HTTPException(status_code=404, detail="Combo não encontrado")
    
    update_data = combo.dict(exclude_unset=True, exclude={"passeio_ids"})
    for key, value in update_data.items():
        setattr(db_combo, key, value)
    
    if combo.passeio_ids:
        db.query(ComboPasseio).filter(ComboPasseio.combo_id == combo_id).delete()
        for passeio_id in combo.passeio_ids:
            combo_passeio = ComboPasseio(combo_id=combo_id, passeio_id=passeio_id)
            db.add(combo_passeio)
    
    db.commit()
    db.refresh(db_combo)
    db_combo.passeios = [cp.passeio for cp in db_combo.combo_passeios]
    return db_combo

@app.delete("/api/combos/{combo_id}")
def deletar_combo(combo_id: int, db: Session = Depends(get_db)):
    db_combo = db.query(Combo).filter(Combo.id == combo_id).first()
    if not db_combo:
        raise HTTPException(status_code=404, detail="Combo não encontrado")
    db_combo.ativo = False
    db.commit()
    return {"message": "Combo removido com sucesso"}

@app.get("/api/datas-disponiveis", response_model=List[DataDisponivelResponse])
def listar_datas_disponiveis(db: Session = Depends(get_db)):
    return db.query(DataDisponivel).filter(DataDisponivel.data >= date.today()).all()

@app.post("/api/datas-disponiveis", response_model=DataDisponivelResponse)
def criar_data_disponivel(data: DataDisponivelCreate, db: Session = Depends(get_db)):
    db_data = DataDisponivel(**data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data

@app.delete("/api/datas-disponiveis/{data_id}")
def deletar_data_disponivel(data_id: int, db: Session = Depends(get_db)):
    db_data = db.query(DataDisponivel).filter(DataDisponivel.id == data_id).first()
    if not db_data:
        raise HTTPException(status_code=404, detail="Data não encontrada")
    db.delete(db_data)
    db.commit()
    return {"message": "Data removida com sucesso"}

@app.post("/api/reservas", response_model=ReservaResponse)
def criar_reserva(reserva: ReservaCreate, db: Session = Depends(get_db)):
    import random
    import string
    codigo = "VM-" + "".join(random.choices(string.digits, k=4))
    
    db_reserva = Reserva(
        codigo=codigo,
        **reserva.dict()
    )
    db.add(db_reserva)
    db.commit()
    db.refresh(db_reserva)
    return db_reserva

@app.get("/api/reservas", response_model=List[ReservaResponse])
def listar_reservas(db: Session = Depends(get_db)):
    return db.query(Reserva).order_by(Reserva.criado_em.desc()).all()

@app.get("/api/reservas/{reserva_id}", response_model=ReservaResponse)
def obter_reserva(reserva_id: int, db: Session = Depends(get_db)):
    reserva = db.query(Reserva).filter(Reserva.id == reserva_id).first()
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva não encontrada")
    return reserva

@app.put("/api/reservas/{reserva_id}/confirmar")
def confirmar_reserva(reserva_id: int, db: Session = Depends(get_db)):
    reserva = db.query(Reserva).filter(Reserva.id == reserva_id).first()
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva não encontrada")
    reserva.status_pagamento = "pago"
    db.commit()
    return {"message": "Reserva confirmada", "reserva": reserva}

@app.get("/api/configuracao")
def obter_configuracao(db: Session = Depends(get_db)):
    config = db.query(Configuracao).first()
    if not config:
        config = Configuracao(
            whatsapp_admin="",
            nome_empresa="VillaMaravilha",
            desconto_pix=5
        )
        db.add(config)
        db.commit()
        db.refresh(config)
    return config

@app.put("/api/configuracao")
def atualizar_configuracao(config: ConfiguracaoUpdate, db: Session = Depends(get_db)):
    db_config = db.query(Configuracao).first()
    if not db_config:
        db_config = Configuracao(**config.dict())
        db.add(db_config)
    else:
        for key, value in config.dict(exclude_unset=True).items():
            setattr(db_config, key, value)
    db.commit()
    db.refresh(db_config)
    return db_config

@app.get("/api/whatsapp/cliente")
def gerar_link_whatsapp_cliente(
    nome: str,
    passeio: str,
    data: str,
    valor: float,
    codigo: str,
    db: Session = Depends(get_db)
):
    config = db.query(Configuracao).first()
    admin_phone = config.whatsapp_admin if config else ""
    
    mensagem = f"""🎉 *Reserva Confirmada!*

Olá {nome}!

Sua aventura em Arraial do Cabo está garantida!

📋 *Detalhes da Reserva:*
• Passeio: {passeio}
• Data: {data}
• Valor: R$ {valor:.2f}
• Código: #{codigo}

✅ Pagamento confirmado!

Enviamos o voucher para seu WhatsApp.
Prepare as malas e o protetor solar! 🌊☀️

*VillaMaravilha Turismo*"""
    
    import urllib.parse
    mensagem_encoded = urllib.parse.quote(mensagem)
    
    return {"mensagem": mensagem, "link": f"https://wa.me/?text={mensagem_encoded}"}

@app.get("/api/whatsapp/admin")
def gerar_link_whatsapp_admin(
    nome: str,
    telefone: str,
    passeio: str,
    data: str,
    valor: float,
    adultos: int,
    criancas: int,
    codigo: str,
    db: Session = Depends(get_db)
):
    config = db.query(Configuracao).first()
    admin_phone = config.whatsapp_admin if config else ""
    
    mensagem = f"""🔔 *Nova Reserva!*

📋 *Detalhes:*
• Cliente: {nome}
• Telefone: {telefone}
• Passeio: {passeio}
• Data: {data}
• Adultos: {adultos}
• Crianças: {criancas}
• Valor: R$ {valor:.2f}
• Código: #{codigo}

✅ Pagamento confirmado!"""
    
    import urllib.parse
    mensagem_encoded = urllib.parse.quote(mensagem)
    
    if admin_phone:
        return {"mensagem": mensagem, "link": f"https://wa.me/{admin_phone}?text={mensagem_encoded}"}
    return {"mensagem": mensagem, "link": f"https://wa.me/?text={mensagem_encoded}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
