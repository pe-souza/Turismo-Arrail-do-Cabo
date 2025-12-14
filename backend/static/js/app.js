const API_BASE = '';

const API = {
    async getPasseios() {
        try {
            const res = await fetch(`${API_BASE}/api/passeios`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar passeios:', error);
            return [];
        }
    },

    async getPasseio(id) {
        try {
            const res = await fetch(`${API_BASE}/api/passeios/${id}`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar passeio:', error);
            return null;
        }
    },

    async criarPasseio(data) {
        const res = await fetch(`${API_BASE}/api/passeios`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    },

    async atualizarPasseio(id, data) {
        const res = await fetch(`${API_BASE}/api/passeios/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    },

    async deletarPasseio(id) {
        const res = await fetch(`${API_BASE}/api/passeios/${id}`, {
            method: 'DELETE'
        });
        return await res.json();
    },

    async getCombos() {
        try {
            const res = await fetch(`${API_BASE}/api/combos`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar combos:', error);
            return [];
        }
    },

    async getCombo(id) {
        try {
            const res = await fetch(`${API_BASE}/api/combos/${id}`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar combo:', error);
            return null;
        }
    },

    async criarCombo(data) {
        const res = await fetch(`${API_BASE}/api/combos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    },

    async atualizarCombo(id, data) {
        const res = await fetch(`${API_BASE}/api/combos/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    },

    async deletarCombo(id) {
        const res = await fetch(`${API_BASE}/api/combos/${id}`, {
            method: 'DELETE'
        });
        return await res.json();
    },

    async getDatasDisponiveis() {
        try {
            const res = await fetch(`${API_BASE}/api/datas-disponiveis`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar datas:', error);
            return [];
        }
    },

    async criarDataDisponivel(data) {
        const res = await fetch(`${API_BASE}/api/datas-disponiveis`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    },

    async deletarDataDisponivel(id) {
        const res = await fetch(`${API_BASE}/api/datas-disponiveis/${id}`, {
            method: 'DELETE'
        });
        return await res.json();
    },

    async getReservas() {
        try {
            const res = await fetch(`${API_BASE}/api/reservas`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar reservas:', error);
            return [];
        }
    },

    async criarReserva(data) {
        const res = await fetch(`${API_BASE}/api/reservas`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        if (!res.ok) {
            throw new Error('Erro ao criar reserva');
        }
        return await res.json();
    },

    async confirmarReserva(id) {
        const res = await fetch(`${API_BASE}/api/reservas/${id}/confirmar`, {
            method: 'PUT'
        });
        return await res.json();
    },

    async getConfiguracao() {
        try {
            const res = await fetch(`${API_BASE}/api/configuracao`);
            return await res.json();
        } catch (error) {
            console.error('Erro ao buscar configuração:', error);
            return {};
        }
    },

    async atualizarConfiguracao(data) {
        const res = await fetch(`${API_BASE}/api/configuracao`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return await res.json();
    }
};

function createPasseioCard(passeio) {
    return `
        <div class="passeio-card">
            <div class="passeio-image">
                <img src="${passeio.imagem || 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800'}" alt="${passeio.nome}">
                <span class="passeio-rating">${passeio.avaliacao || 5.0}</span>
                ${passeio.preco_original ? '<span class="passeio-tag">PROMOÇÃO</span>' : ''}
            </div>
            <div class="passeio-content">
                <h3 class="passeio-title">${passeio.nome}</h3>
                <p class="passeio-description">${passeio.descricao_curta || passeio.descricao || ''}</p>
                <div class="passeio-meta">
                    ${passeio.duracao ? `<span>⏱ ${passeio.duracao}</span>` : ''}
                    ${passeio.max_pessoas ? `<span>👥 Até ${passeio.max_pessoas} pessoas</span>` : ''}
                </div>
                <div class="passeio-footer">
                    <div class="passeio-price">
                        ${passeio.preco_original ? `<del>R$ ${passeio.preco_original.toFixed(2)}</del>` : ''}
                        <strong>R$ ${passeio.preco.toFixed(2)}</strong>
                        <span>/pessoa</span>
                    </div>
                    <a href="/agendar?tipo=passeio&id=${passeio.id}" class="btn btn-primary">Agendar →</a>
                </div>
            </div>
        </div>
    `;
}

function formatDate(dateStr) {
    if (!dateStr) return '-';
    const date = new Date(dateStr + 'T12:00:00');
    return date.toLocaleDateString('pt-BR');
}

function formatCurrency(value) {
    return `R$ ${parseFloat(value).toFixed(2)}`;
}

document.addEventListener('DOMContentLoaded', () => {
    const searchDate = document.getElementById('searchDate');
    if (searchDate) {
        const today = new Date();
        today.setDate(today.getDate() + 1);
        searchDate.valueAsDate = today;
    }
});
