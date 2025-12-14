from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime

class PasseioBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    descricao_curta: Optional[str] = None
    preco: float
    preco_original: Optional[float] = None
    duracao: Optional[str] = None
    imagem: Optional[str] = None
    incluso: Optional[str] = None
    avaliacao: Optional[float] = 5.0
    max_pessoas: Optional[int] = 10

class PasseioCreate(PasseioBase):
    pass

class PasseioUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    descricao_curta: Optional[str] = None
    preco: Optional[float] = None
    preco_original: Optional[float] = None
    duracao: Optional[str] = None
    imagem: Optional[str] = None
    incluso: Optional[str] = None
    avaliacao: Optional[float] = None
    max_pessoas: Optional[int] = None
    ativo: Optional[bool] = None

class PasseioResponse(PasseioBase):
    id: int
    ativo: bool
    criado_em: datetime
    
    class Config:
        from_attributes = True

class ComboBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: float
    preco_original: Optional[float] = None
    duracao: Optional[str] = None
    imagem: Optional[str] = None
    destaque: Optional[bool] = False
    economia: Optional[float] = None

class ComboCreate(ComboBase):
    passeio_ids: List[int] = []

class ComboUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    preco_original: Optional[float] = None
    duracao: Optional[str] = None
    imagem: Optional[str] = None
    destaque: Optional[bool] = None
    economia: Optional[float] = None
    ativo: Optional[bool] = None
    passeio_ids: Optional[List[int]] = None

class ComboResponse(ComboBase):
    id: int
    ativo: bool
    criado_em: datetime
    passeios: List[PasseioResponse] = []
    
    class Config:
        from_attributes = True

class DataDisponivelBase(BaseModel):
    data: date
    vagas: Optional[int] = 20

class DataDisponivelCreate(DataDisponivelBase):
    pass

class DataDisponivelResponse(DataDisponivelBase):
    id: int
    ativo: bool
    
    class Config:
        from_attributes = True

class ReservaBase(BaseModel):
    nome_cliente: str
    email: Optional[str] = None
    telefone: str
    data_passeio: date
    horario: Optional[str] = "08:30"
    adultos: Optional[int] = 1
    criancas: Optional[int] = 0
    tipo_item: str
    item_id: int
    item_nome: str
    valor_total: float
    forma_pagamento: str

class ReservaCreate(ReservaBase):
    pass

class ReservaResponse(ReservaBase):
    id: int
    codigo: str
    status_pagamento: str
    criado_em: datetime
    
    class Config:
        from_attributes = True

class ConfiguracaoUpdate(BaseModel):
    whatsapp_admin: Optional[str] = None
    nome_empresa: Optional[str] = None
    desconto_pix: Optional[float] = None
