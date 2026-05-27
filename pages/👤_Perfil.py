import streamlit as st

# ─── Configuração ─────────────────────────────────────────────────────────────
st.set_page_config(page_title="EduTrack", page_icon="🎓", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: #0b0d14;
    color: #e2e4ef;
}

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 56px 0 40px;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: rgba(99,102,241,0.12);
    border: 1px solid rgba(99,102,241,0.35);
    color: #818cf8;
    border-radius: 30px;
    padding: 5px 16px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 20px;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.6rem;
    font-weight: 800;
    letter-spacing: -2px;
    line-height: 1;
    color: #fff;
    margin-bottom: 8px;
}
.hero-title span {
    background: linear-gradient(135deg, #6366f1 0%, #a78bfa 50%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-sub {
    font-size: 1rem;
    color: #6b7280;
    font-weight: 300;
    max-width: 420px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ── Seção ── */
.section-label {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #4b5563;
    margin-bottom: 16px;
}
.about-box {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 18px;
    padding: 28px 32px;
    font-size: 0.95rem;
    color: #9ca3af;
    line-height: 1.75;
    margin-bottom: 28px;
}
.about-box strong { color: #e2e4ef; }

/* ── Feature grid ── */
.features-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 14px;
    margin-bottom: 28px;
}
.feat-card {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 14px;
    padding: 18px 20px;
    display: flex;
    align-items: flex-start;
    gap: 14px;
    transition: border-color 0.2s, transform 0.2s;
}
.feat-card:hover {
    border-color: #6366f1;
    transform: translateY(-2px);
}
.feat-icon {
    width: 36px;
    height: 36px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1rem;
    flex-shrink: 0;
}
.feat-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.88rem;
    font-weight: 700;
    color: #e2e4ef;
    margin-bottom: 3px;
}
.feat-desc {
    font-size: 0.78rem;
    color: #6b7280;
    line-height: 1.4;
}

/* ── Stack de tecnologias ── */
.tech-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 28px;
}
.tech-pill {
    background: #13161f;
    border: 1px solid #1e2130;
    border-radius: 8px;
    padding: 7px 14px;
    font-size: 0.8rem;
    font-weight: 500;
    color: #9ca3af;
    display: flex;
    align-items: center;
    gap: 7px;
    transition: border-color 0.2s;
}
.tech-pill:hover { border-color: #6366f1; color: #c7d2fe; }
.tech-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
}

/* ── Card do aluno ── */
.aluno-card {
    background: linear-gradient(135deg, #13161f 0%, #1a1040 100%);
    border: 1px solid #2d2060;
    border-radius: 18px;
    padding: 28px 32px;
    display: flex;
    align-items: center;
    gap: 24px;
    margin-bottom: 28px;
}
.aluno-avatar {
    width: 64px; height: 64px;
    border-radius: 16px;
    background: linear-gradient(135deg, #6366f1, #a78bfa);
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #fff;
    flex-shrink: 0;
}
.aluno-nome {
    font-family: 'Syne', sans-serif;
    font-size: 1.2rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 4px;
}
.aluno-info {
    font-size: 0.82rem;
    color: #818cf8;
    margin-bottom: 2px;
}
.aluno-projeto {
    font-size: 0.78rem;
    color: #4b5563;
}

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 24px 0 8px;
    font-size: 0.75rem;
    color: #374151;
}

footer { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">Innovation Lab · 2026</div>
    <div class="hero-title">Edu<span>Track</span></div>
    <p class="hero-sub">Sistema acadêmico para organização de disciplinas, tarefas e acompanhamento de progresso.</p>
</div>
""", unsafe_allow_html=True)

# ── Sobre ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Sobre o sistema</div>', unsafe_allow_html=True)
st.markdown("""
<div class="about-box">
    O <strong>EduTrack</strong> é uma plataforma acadêmica desenvolvida para centralizar a gestão de
    disciplinas e tarefas em um único lugar. Com ele é possível cadastrar disciplinas,
    acompanhar prazos, filtrar tarefas por status e visualizar o progresso dos estudos de
    forma simples e objetiva — tudo integrado a uma API em tempo real.
</div>
""", unsafe_allow_html=True)

# ── Funcionalidades ───────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Funcionalidades</div>', unsafe_allow_html=True)

features = [
    ("📚", "#6366f1", "Gestão de Disciplinas",   "Cadastre, edite e remova disciplinas com professor e descrição."),
    ("✅", "#10b981", "Controle de Tarefas",      "Crie tarefas, defina prazos e marque como concluídas."),
    ("🔍", "#f59e0b", "Filtros & Busca",          "Filtre por status, busque por nome e ordene como preferir."),
    ("☁️", "#3b82f6", "API Xano",                 "Dados persistidos em nuvem via integração REST com Xano."),
    ("📤", "#ec4899", "Exportação",               "Exporte disciplinas em CSV ou Excel com um clique."),
    ("📊", "#8b5cf6", "Métricas & Progresso",     "Acompanhe visualmente o avanço nas tarefas e disciplinas."),
]

grid_html = '<div class="features-grid">'
for icon, cor, titulo, desc in features:
    grid_html += f"""
    <div class="feat-card">
        <div class="feat-icon" style="background:{cor}22;color:{cor}">{icon}</div>
        <div>
            <div class="feat-title">{titulo}</div>
            <div class="feat-desc">{desc}</div>
        </div>
    </div>"""
grid_html += "</div>"
st.markdown(grid_html, unsafe_allow_html=True)

# ── Tecnologias ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Stack Tecnológico</div>', unsafe_allow_html=True)

techs = [
    ("🐍", "#3b82f6", "Python"),
    ("🎈", "#ec4899", "Streamlit"),
    ("☁️", "#10b981", "Xano"),
    ("🔗", "#f59e0b", "API REST"),
    ("🐼", "#8b5cf6", "Pandas"),
]

pills = "".join([
    f'<div class="tech-pill"><div class="tech-dot" style="background:{cor}"></div>{nome}</div>'
    for _, cor, nome in techs
])
st.markdown(f'<div class="tech-row">{pills}</div>', unsafe_allow_html=True)

# ── Aluno ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Desenvolvido por</div>', unsafe_allow_html=True)
st.markdown("""
<div class="aluno-card">
    <div class="aluno-avatar">L</div>
    <div>
        <div class="aluno-nome">Lucas Pereira Pontes</div>
        <div class="aluno-info">🎓 Innovation Lab</div>
        <div class="aluno-projeto">Python · Streamlit · Xano · API REST</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown('<div class="footer">EduTrack © 2026 · Feito com 🤍 e Python</div>', unsafe_allow_html=True)