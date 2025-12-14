from database import SessionLocal, engine, Base
from models import Passeio, Combo, ComboPasseio, DataDisponivel, Configuracao
from datetime import date, timedelta

Base.metadata.create_all(bind=engine)

db = SessionLocal()

existing = db.query(Passeio).first()
if existing:
    print("Dados já existem no banco. Pulando seed...")
    db.close()
    exit()

passeios = [
    Passeio(
        nome="Passeio de Escuna Ilhas Tropicais",
        descricao="Navegue pelas águas cristalinas, com paradas para mergulho e almoço incluso a bordo. A melhor vibe de Arraial!",
        descricao_curta="Navegue pelas águas cristalinas com mergulho e almoço incluso",
        preco=150.00,
        preco_original=180.00,
        duracao="6 horas",
        imagem="https://images.unsplash.com/photo-1544551763-46a013bb70d5?w=800",
        incluso="Almoço, Equipamento de mergulho",
        avaliacao=4.9,
        max_pessoas=30
    ),
    Passeio(
        nome="Mergulho nos Corais",
        descricao="Equipamento completo e instrutor bilíngue. Descubra a vida marinha local de forma segura.",
        descricao_curta="Equipamento completo e instrutor bilíngue",
        preco=220.00,
        preco_original=None,
        duracao="3 horas",
        imagem="https://images.unsplash.com/photo-1682687220742-aba13b6e50ba?w=800",
        incluso="Equipamento completo, Instrutor",
        avaliacao=4.9,
        max_pessoas=8
    ),
    Passeio(
        nome="Passeio de Buggy nas Dunas",
        descricao="Aventura e adrenalina garantidas com visual panorâmico do pôr do sol.",
        descricao_curta="Aventura e adrenalina com visual do pôr do sol",
        preco=120.00,
        preco_original=None,
        duracao="4 horas",
        imagem="https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=800",
        incluso="Transfer, Guia local",
        avaliacao=4.8,
        max_pessoas=4
    ),
    Passeio(
        nome="Pôr do Sol no Rio Buranhém",
        descricao="Desfrute de um final de tarde inesquecível navegando pelas águas calmas do rio. Inclui drinks e petiscos regionais ao som de música ao vivo.",
        descricao_curta="Final de tarde navegando com drinks e música ao vivo",
        preco=180.00,
        preco_original=None,
        duracao="3 horas",
        imagem="https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800",
        incluso="Drinks, Petiscos",
        avaliacao=4.9,
        max_pessoas=10
    ),
    Passeio(
        nome="Mergulho em Recife de Fora",
        descricao="Explore a vida marinha em uma das maiores reservas de corais do Brasil. Equipamento de snorkeling completo e instrutor guia incluídos.",
        descricao_curta="Explore uma das maiores reservas de corais do Brasil",
        preco=250.00,
        preco_original=None,
        duracao="4 horas",
        imagem="https://images.unsplash.com/photo-1682687982501-1e58ab814714?w=800",
        incluso="Lanche, Equipamento",
        avaliacao=5.0,
        max_pessoas=12
    ),
    Passeio(
        nome="Expedição Praia do Espelho",
        descricao="Considerada uma das praias mais bonitas do Brasil. Caminhada ecológica, banho de mar em piscinas naturais e almoço em restaurante local.",
        descricao_curta="Uma das praias mais bonitas do Brasil",
        preco=320.00,
        preco_original=None,
        duracao="8 horas",
        imagem="https://images.unsplash.com/photo-1519046904884-53103b34b206?w=800",
        incluso="Transporte, Almoço",
        avaliacao=4.8,
        max_pessoas=15
    ),
    Passeio(
        nome="Tour Histórico Arraial",
        descricao="Conheça a Igreja Matriz, o Mirante das Fitas e as lojas de artesanato local. Um mergulho na história e cultura da nossa vila.",
        descricao_curta="Mergulho na história e cultura local",
        preco=90.00,
        preco_original=None,
        duracao="2 horas",
        imagem="https://images.unsplash.com/photo-1533106497176-45ae19e68ba2?w=800",
        incluso="Guia bilíngue",
        avaliacao=4.7,
        max_pessoas=20
    ),
    Passeio(
        nome="Quadriciclo Eco Adventure",
        descricao="Aventura off-road por trilhas exclusivas na mata atlântica. Diversão e adrenalina com segurança e contato direto com a natureza.",
        descricao_curta="Aventura off-road na mata atlântica",
        preco=280.00,
        preco_original=None,
        duracao="2.5 horas",
        imagem="https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800",
        incluso="Equipamentos, Seguro",
        avaliacao=4.9,
        max_pessoas=6
    ),
]

for passeio in passeios:
    db.add(passeio)
db.commit()

for passeio in passeios:
    db.refresh(passeio)

combos = [
    {
        "nome": "Aventura Aquática",
        "descricao": "O melhor das águas de Arraial em um pacote completo",
        "preco": 380.00,
        "preco_original": 450.00,
        "duracao": "2 Dias",
        "imagem": "https://images.unsplash.com/photo-1682687220742-aba13b6e50ba?w=800",
        "destaque": False,
        "economia": 70.00,
        "passeio_ids": [1, 2]
    },
    {
        "nome": "Rota das Emoções",
        "descricao": "O pacote mais completo para explorar tudo",
        "preco": 650.00,
        "preco_original": 870.00,
        "duracao": "3 Dias",
        "imagem": "https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=800",
        "destaque": True,
        "economia": 220.00,
        "passeio_ids": [3, 8, 4]
    },
    {
        "nome": "Relax Total",
        "descricao": "Para quem quer relaxar e curtir",
        "preco": 250.00,
        "preco_original": 300.00,
        "duracao": "1 Dia",
        "imagem": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800",
        "destaque": False,
        "economia": 50.00,
        "passeio_ids": [4, 7]
    },
]

for combo_data in combos:
    passeio_ids = combo_data.pop("passeio_ids")
    combo = Combo(**combo_data)
    db.add(combo)
    db.commit()
    db.refresh(combo)
    
    for pid in passeio_ids:
        cp = ComboPasseio(combo_id=combo.id, passeio_id=pid)
        db.add(cp)
    db.commit()

for i in range(30):
    data = DataDisponivel(
        data=date.today() + timedelta(days=i+1),
        vagas=20
    )
    db.add(data)
db.commit()

config = Configuracao(
    whatsapp_admin="5522999999999",
    nome_empresa="VillaMaravilha",
    desconto_pix=5
)
db.add(config)
db.commit()

print("Dados de exemplo inseridos com sucesso!")
db.close()
