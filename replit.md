# VillaMaravilha - Sistema de Passeios Turísticos

## Visão Geral
Site de agendamento e pagamento de passeios turísticos em Arraial do Cabo com backend Python (FastAPI) e frontend responsivo HTML/CSS/JS.

## Estrutura do Projeto
```
backend/
├── main.py           # FastAPI app principal
├── database.py       # Configuração SQLite
├── models.py         # Modelos SQLAlchemy
├── schemas.py        # Schemas Pydantic
├── seed_data.py      # Dados de exemplo
└── static/           # Frontend HTML/CSS/JS
    ├── css/styles.css
    ├── js/app.js
    ├── index.html, passeios.html, combos.html
    ├── agendar.html, pagamento.html, confirmacao.html
    └── admin.html    # Painel administrativo
```

## Tecnologias
- **Backend**: Python 3.11, FastAPI, SQLAlchemy, SQLite
- **Frontend**: HTML5, CSS3, JavaScript vanilla
- **Design**: Mobile-first, cores praianas (azul, branco, areia)

## Como Rodar
```bash
cd backend && python main.py
```
Acesse: http://localhost:5000

## API Endpoints
- GET/POST `/api/passeios` - Gerenciar passeios
- GET/POST `/api/combos` - Gerenciar combos
- GET/POST `/api/reservas` - Gerenciar reservas
- GET/POST `/api/datas-disponiveis` - Datas disponíveis
- GET/PUT `/api/configuracao` - Configurações

## Funcionalidades Implementadas
- [x] Página inicial com hero e destaques
- [x] Listagem de passeios com cards
- [x] Página de combos promocionais
- [x] Fluxo de agendamento completo
- [x] Página de pagamento (PIX e cartão)
- [x] Confirmação com voucher
- [x] Painel administrativo
- [x] Integração WhatsApp (links automáticos)
- [x] INSTRUÇÕES.txt completo

## Preferências do Usuário
- Backend obrigatoriamente em Python
- Design praiano clean e moderno
- Mobile-first
- Sem animações excessivas
