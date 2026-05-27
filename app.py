import streamlit as st
import requests
from datetime import date

# ─── Configuração ─────────────────────────────────────────────────────────────
st.set_page_config(page_title="EduTrack", page_icon="🎓", layout="wide")

API_URL = "https://x8ki-letl-twmt.n7.xano.io/api:VSrQK43a"

# ─── Estilos ──────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp { background: #0b0d14; color: #e2e4ef; }

/* ── Greeting ── */
.greeting {
    padding: 36px 0 24px;
}
.greeting-sub {
    font-size: 0.9rem;
    color: #4b5563;
    margin-bottom: 6px;
    letter-spacing: 0.5px;
}
.greeting-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    color: #fff;
    letter-spacing: -1px;
    line-height: 1.1;
}
.greeting-title span {
    background: linear-gradient(135deg, #6366f1, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

/* ── Stat cards ── */
.stat-card {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 18px;
    padding: 24px 26px;
    position: relative;
    overflow: hidden;
    transition: border-color 0.2s, transform 0.2s;
}
.stat-card:hover {
    border-color: #6366f1;
    transform: translateY(-2px);
}
.stat-card::after {
    content: '';
    position: absolute;
    top: -30px; right: -30px;
    width: 90px; height: 90px;
    border-radius: 50%;
    opacity: 0.07;
}
.stat-icon {
    font-size: 1.4rem;
    margin-bottom: 12px;
    display: block;
}
.stat-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #4b5563;
    font-weight: 600;
    margin-bottom: 6px;
}
.stat-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.4rem;
    font-weight: 800;
    color: #fff;
    line-height: 1;
}
.stat-value.accent  { color: #6366f1; }
.stat-value.green   { color: #10b981; }
.stat-value.yellow  { color: #f59e0b; }
.stat-value.pink    { color: #f472b6; }

/* ── Seção ── */
.section-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #4b5563;
    margin: 28px 0 14px;
}

/* ── Progresso ── */
.progress-box {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 18px;
    padding: 26px 30px;
}
.progress-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 14px;
}
.progress-title {
    font-family: 'Syne', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #e2e4ef;
}
.progress-pct {
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #6366f1;
}
.progress-track {
    background: #1e2130;
    border-radius: 999px;
    height: 10px;
    overflow: hidden;
    margin-bottom: 10px;
}
.progress-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #6366f1, #a78bfa);
    transition: width 0.6s ease;
}
.progress-caption {
    font-size: 0.78rem;
    color: #4b5563;
}

/* ── Quick access ── */
.quick-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr;
    gap: 14px;
    margin-bottom: 28px;
}
.quick-card {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 16px;
    padding: 22px 24px;
    text-decoration: none;
    transition: all 0.2s;
    cursor: pointer;
}
.quick-card:hover {
    border-color: #6366f1;
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(99,102,241,0.1);
}
.quick-icon {
    font-size: 1.8rem;
    margin-bottom: 10px;
    display: block;
}
.quick-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    color: #e2e4ef;
    margin-bottom: 5px;
}
.quick-desc {
    font-size: 0.78rem;
    color: #4b5563;
    line-height: 1.4;
}

/* ── Tarefas recentes ── */
.tarefa-row {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 10px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    transition: border-color 0.2s;
}
.tarefa-row:hover { border-color: #2d3148; }
.tarefa-titulo {
    font-size: 0.88rem;
    font-weight: 500;
    color: #e2e4ef;
}
.tarefa-disc {
    font-size: 0.75rem;
    color: #4b5563;
    margin-top: 2px;
}
.tag {
    font-size: 0.7rem;
    font-weight: 600;
    border-radius: 20px;
    padding: 3px 10px;
    letter-spacing: 0.3px;
}
.tag-pendente  { background: rgba(245,158,11,0.12); color: #f59e0b; border: 1px solid rgba(245,158,11,0.25); }
.tag-concluida { background: rgba(16,185,129,0.12); color: #10b981; border: 1px solid rgba(16,185,129,0.25); }
.tag-atrasada  { background: rgba(239,68,68,0.12);  color: #ef4444; border: 1px solid rgba(239,68,68,0.25); }

footer { display: none !important; }
div[data-testid="stMetric"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ─── Funções de dados ──────────────────────────────────────────────────────────
@st.cache_data(ttl=30, show_spinner=False)
def get_disciplinas():
    try:
        r = requests.get(f"{API_URL}/subjects", timeout=8)
        r.raise_for_status()
        return r.json()
    except Exception:
        return []

def get_tarefas():
    return st.session_state.get("tarefas", [
        {"titulo": "Estudar Python",       "disciplina": "Python",         "prazo": date(2026, 4, 20), "status": "Pendente"},
        {"titulo": "Finalizar CRUD",        "disciplina": "Innovation Lab", "prazo": date(2026, 5, 22), "status": "Concluída"},
        {"titulo": "Apresentação AP2",      "disciplina": "Database Design","prazo": date(2026, 6, 10), "status": "Pendente"},
        {"titulo": "Relatório final",       "disciplina": "Innovation Lab", "prazo": date(2026, 5, 15), "status": "Pendente"},
        {"titulo": "Exercícios SQL",        "disciplina": "SQL",            "prazo": date(2026, 5, 18), "status": "Concluída"},
    ])

# ─── Dados ────────────────────────────────────────────────────────────────────
hoje         = date.today()
disciplinas  = get_disciplinas()
tarefas      = get_tarefas()

total_disc   = len(disciplinas)
total_t      = len(tarefas)
concluidas   = [t for t in tarefas if t["status"] == "Concluída"]
pendentes    = [t for t in tarefas if t["status"] == "Pendente"]
atrasadas    = [t for t in tarefas if t["prazo"] < hoje and t["status"] != "Concluída"]
pct          = int(len(concluidas) / total_t * 100) if total_t else 0

# ─── Saudação dinâmica ────────────────────────────────────────────────────────
hora = __import__("datetime").datetime.now().hour
saudacao = "Bom dia" if hora < 12 else "Boa tarde" if hora < 18 else "Boa noite"

st.markdown(f"""
<div class="greeting">
    <div class="greeting-sub">{saudacao}, Lucas 👋</div>
    <div class="greeting-title">Seu painel de <span>estudos</span></div>
</div>
""", unsafe_allow_html=True)

# ─── Stats ────────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)

cards = [
    (c1, "📚", "Disciplinas",     total_disc,       "accent"),
    (c2, "📝", "Tarefas Totais",  total_t,          ""),
    (c3, "✅", "Concluídas",      len(concluidas),  "green"),
    (c4, "⚠️", "Atrasadas",       len(atrasadas),   "yellow" if not atrasadas else "pink"),
]

for col, icon, label, valor, cls in cards:
    with col:
        st.markdown(f"""
        <div class="stat-card">
            <span class="stat-icon">{icon}</span>
            <div class="stat-label">{label}</div>
            <div class="stat-value {cls}">{valor}</div>
        </div>
        """, unsafe_allow_html=True)

# ─── Progresso ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Progresso geral</div>', unsafe_allow_html=True)

col_prog, col_quick = st.columns([1.4, 1])

with col_prog:
    st.markdown(f"""
    <div class="progress-box">
        <div class="progress-header">
            <span class="progress-title">Tarefas concluídas</span>
            <span class="progress-pct">{pct}%</span>
        </div>
        <div class="progress-track">
            <div class="progress-fill" style="width:{pct}%"></div>
        </div>
        <div class="progress-caption">{len(concluidas)} de {total_t} tarefas · {len(atrasadas)} atrasada(s)</div>
    </div>
    """, unsafe_allow_html=True)

with col_quick:
    st.markdown("""
    <div class="progress-box" style="height:100%;box-sizing:border-box">
        <div class="progress-header" style="margin-bottom:10px">
            <span class="progress-title">Acesso rápido</span>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px">
            <div class="tarefa-row" style="margin-bottom:0;cursor:pointer">
                <span style="font-size:0.85rem;color:#e2e4ef">📚 Disciplinas</span>
                <span style="font-size:0.72rem;color:#4b5563">→</span>
            </div>
            <div class="tarefa-row" style="margin-bottom:0;cursor:pointer">
                <span style="font-size:0.85rem;color:#e2e4ef">📝 Tarefas</span>
                <span style="font-size:0.72rem;color:#4b5563">→</span>
            </div>
            <div class="tarefa-row" style="margin-bottom:0;cursor:pointer">
                <span style="font-size:0.85rem;color:#e2e4ef">👤 Perfil</span>
                <span style="font-size:0.72rem;color:#4b5563">→</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ─── Tarefas recentes ─────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Tarefas recentes</div>', unsafe_allow_html=True)

col_rec, col_at = st.columns(2)

with col_rec:
    st.markdown('<div style="font-size:0.78rem;color:#4b5563;margin-bottom:10px">Últimas adicionadas</div>', unsafe_allow_html=True)
    for t in tarefas[-4:]:
        atrasada = t["prazo"] < hoje and t["status"] != "Concluída"
        if atrasada:
            tag = '<span class="tag tag-atrasada">Atrasada</span>'
        elif t["status"] == "Concluída":
            tag = '<span class="tag tag-concluida">Concluída</span>'
        else:
            tag = '<span class="tag tag-pendente">Pendente</span>'

        st.markdown(f"""
        <div class="tarefa-row">
            <div>
                <div class="tarefa-titulo">{t['titulo']}</div>
                <div class="tarefa-disc">{t['disciplina']} · {t['prazo'].strftime('%d/%m/%Y')}</div>
            </div>
            {tag}
        </div>
        """, unsafe_allow_html=True)

with col_at:
    st.markdown('<div style="font-size:0.78rem;color:#4b5563;margin-bottom:10px">Pendentes e atrasadas</div>', unsafe_allow_html=True)
    urgentes = sorted(
        [t for t in tarefas if t["status"] != "Concluída"],
        key=lambda x: x["prazo"]
    )[:4]

    if not urgentes:
        st.markdown('<div style="font-size:0.85rem;color:#4b5563;padding:14px 0">Nenhuma tarefa pendente 🎉</div>', unsafe_allow_html=True)
    else:
        for t in urgentes:
            atrasada = t["prazo"] < hoje
            tag = '<span class="tag tag-atrasada">Atrasada</span>' if atrasada else '<span class="tag tag-pendente">Pendente</span>'
            dias = (t["prazo"] - hoje).days
            legenda = f"Venceu há {abs(dias)}d" if atrasada else f"Vence em {dias}d"

            st.markdown(f"""
            <div class="tarefa-row">
                <div>
                    <div class="tarefa-titulo">{t['titulo']}</div>
                    <div class="tarefa-disc">{t['disciplina']} · {legenda}</div>
                </div>
                {tag}
            </div>
            """, unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown('<div style="text-align:center;padding:32px 0 8px;font-size:0.72rem;color:#1f2937">EduTrack © 2026 · Innovation Lab</div>', unsafe_allow_html=True)