import streamlit as st
import requests
import pandas as pd
import io

# ─── Configuração da página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Disciplinas",
    page_icon="📚",
    layout="wide",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Fundo geral */
.stApp {
    background: #0f1117;
    color: #e8e8e8;
}

/* Título principal */
.titulo-principal {
    font-family: 'Syne', sans-serif;
    font-size: 2.6rem;
    font-weight: 800;
    letter-spacing: -1px;
    color: #ffffff;
    margin-bottom: 0;
    line-height: 1.1;
}

.subtitulo {
    font-family: 'DM Sans', sans-serif;
    font-size: 0.95rem;
    color: #6b7280;
    margin-top: 4px;
    margin-bottom: 2rem;
}

/* Cards de métricas */
.metric-card {
    background: #1a1d27;
    border: 1px solid #2a2d3a;
    border-radius: 16px;
    padding: 20px 24px;
    text-align: center;
    transition: border-color 0.2s;
}
.metric-card:hover { border-color: #4f46e5; }
.metric-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #6b7280;
    font-weight: 500;
}
.metric-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.1;
    margin-top: 4px;
}
.metric-accent { color: #6366f1; }

/* Cards de disciplina */
.disc-card {
    background: #1a1d27;
    border: 1px solid #2a2d3a;
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: 14px;
    transition: all 0.2s ease;
    position: relative;
    overflow: hidden;
}
.disc-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 4px;
    background: linear-gradient(180deg, #6366f1, #8b5cf6);
    border-radius: 4px 0 0 4px;
}
.disc-card:hover {
    border-color: #6366f1;
    transform: translateY(-1px);
    box-shadow: 0 8px 30px rgba(99,102,241,0.12);
}
.disc-nome {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 4px;
}
.disc-prof {
    font-size: 0.82rem;
    color: #6366f1;
    font-weight: 500;
    margin-bottom: 8px;
}
.disc-desc {
    font-size: 0.85rem;
    color: #9ca3af;
    line-height: 1.5;
}
.badge {
    display: inline-block;
    background: rgba(99,102,241,0.15);
    color: #818cf8;
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 20px;
    padding: 2px 10px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-right: 6px;
}

/* Inputs */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: #1a1d27 !important;
    border: 1px solid #2a2d3a !important;
    border-radius: 10px !important;
    color: #e8e8e8 !important;
    font-family: 'DM Sans', sans-serif !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15) !important;
}

/* Botão primário */
div[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"],
div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
    color: #fff !important;
    transition: opacity 0.2s !important;
}
div[data-testid="stFormSubmitButton"] button[kind="primaryFormSubmit"]:hover,
div[data-testid="stButton"] button[kind="primary"]:hover {
    opacity: 0.88 !important;
}

/* Botão secundário */
div[data-testid="stButton"] button[kind="secondary"],
div[data-testid="stFormSubmitButton"] button[kind="secondaryFormSubmit"] {
    background: #1a1d27 !important;
    border: 1px solid #2a2d3a !important;
    border-radius: 10px !important;
    color: #9ca3af !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* Tabs */
div[data-testid="stTabs"] button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    color: #6b7280 !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #ffffff !important;
    border-bottom-color: #6366f1 !important;
}

/* Barra de busca label oculto */
div[data-testid="stTextInput"] label { display: none; }

/* Divider */
hr { border-color: #2a2d3a !important; }

/* Alertas */
div[data-testid="stAlert"] {
    border-radius: 10px !important;
    border: none !important;
}

/* Expander */
details {
    background: #1a1d27 !important;
    border: 1px solid #2a2d3a !important;
    border-radius: 12px !important;
    padding: 4px 0 !important;
}

/* Ocultar rodapé Streamlit */
footer { display: none !important; }
</style>
""", unsafe_allow_html=True)

# ─── Constantes ───────────────────────────────────────────────────────────────
API_URL = "https://x8ki-letl-twmt.n7.xano.io/api:VSrQK43a"

CORES_AVATAR = [
    "#6366f1", "#8b5cf6", "#ec4899", "#f59e0b",
    "#10b981", "#3b82f6", "#ef4444", "#14b8a6",
]

# ─── Helpers de API ───────────────────────────────────────────────────────────
@st.cache_data(ttl=30, show_spinner=False)
def get_disciplinas():
    try:
        r = requests.get(f"{API_URL}/subjects", timeout=10)
        r.raise_for_status()
        return r.json(), None
    except requests.exceptions.Timeout:
        return None, "Tempo de conexão esgotado."
    except requests.exceptions.RequestException as e:
        return None, str(e)

def criar_disciplina(payload):
    try:
        r = requests.post(f"{API_URL}/subjects", json=payload, timeout=10)
        r.raise_for_status()
        return True, None
    except requests.exceptions.RequestException as e:
        return False, str(e)

def atualizar_disciplina(id_, payload):
    try:
        r = requests.put(f"{API_URL}/subjects/{id_}", json=payload, timeout=10)
        r.raise_for_status()
        return True, None
    except requests.exceptions.RequestException as e:
        return False, str(e)

def deletar_disciplina(id_):
    try:
        r = requests.delete(f"{API_URL}/subjects/{id_}", timeout=10)
        r.raise_for_status()
        return True, None
    except requests.exceptions.RequestException as e:
        return False, str(e)

def invalidar_cache():
    get_disciplinas.clear()

# ─── Estado ───────────────────────────────────────────────────────────────────
for key, val in [("editando", None), ("confirmar_delete", None), ("view_mode", "cards")]:
    if key not in st.session_state:
        st.session_state[key] = val

# ─── Cabeçalho ────────────────────────────────────────────────────────────────
st.markdown('<p class="titulo-principal">📚 Disciplinas</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitulo">Gerencie disciplinas, professores e descrições em um só lugar.</p>', unsafe_allow_html=True)

# ─── Carregar dados ───────────────────────────────────────────────────────────
disciplinas_raw, erro_api = get_disciplinas()
disciplinas = disciplinas_raw or []

# ─── Métricas ─────────────────────────────────────────────────────────────────
total = len(disciplinas)
com_professor = sum(1 for d in disciplinas if d.get("professor_name", "").strip())
sem_descricao = sum(1 for d in disciplinas if not d.get("description", "").strip())

col_m1, col_m2, col_m3, col_m4 = st.columns(4)
for col, label, valor, accent in [
    (col_m1, "Total",           total,          False),
    (col_m2, "Com Professor",   com_professor,  False),
    (col_m3, "Sem Descrição",   sem_descricao,  True),
    (col_m4, "Cobertura",       f"{int(com_professor/total*100) if total else 0}%", False),
]:
    val_html = f'<div class="metric-value {"metric-accent" if accent and valor > 0 else ""}">{valor}</div>'
    col.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>{val_html}</div>',
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ─── Tabs ─────────────────────────────────────────────────────────────────────
tab_lista, tab_novo, tab_export = st.tabs(["📋  Lista", "➕  Nova Disciplina", "📤  Exportar"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB LISTA
# ══════════════════════════════════════════════════════════════════════════════
with tab_lista:
    if erro_api:
        st.error(f"❌ Não foi possível conectar à API: {erro_api}")
    elif not disciplinas:
        st.info("Nenhuma disciplina cadastrada ainda. Crie a primeira na aba ➕ Nova Disciplina.")
    else:
        # Barra de controles
        col_busca, col_ord, col_view = st.columns([4, 2, 1])

        with col_busca:
            busca = st.text_input("busca", placeholder="🔍  Buscar por nome, professor ou descrição...")

        with col_ord:
            ordenar = st.selectbox(
                "Ordenar",
                ["Nome A→Z", "Nome Z→A", "Professor A→Z"],
                label_visibility="collapsed",
            )

        with col_view:
            modo = st.selectbox("Modo", ["🃏 Cards", "📊 Tabela"], label_visibility="collapsed")

        # Filtro
        lista = list(disciplinas)
        if busca:
            q = busca.lower()
            lista = [
                d for d in lista
                if q in d.get("name", "").lower()
                or q in d.get("professor_name", "").lower()
                or q in d.get("description", "").lower()
            ]

        # Ordenação
        if ordenar == "Nome A→Z":
            lista.sort(key=lambda d: d.get("name", "").lower())
        elif ordenar == "Nome Z→A":
            lista.sort(key=lambda d: d.get("name", "").lower(), reverse=True)
        elif ordenar == "Professor A→Z":
            lista.sort(key=lambda d: d.get("professor_name", "").lower())

        st.caption(f"{len(lista)} disciplina(s) encontrada(s)")
        st.divider()

        if not lista:
            st.info("Nenhuma disciplina encontrada para essa busca.")

        # ── Modo CARDS ──
        elif "Cards" in modo:
            cols = st.columns(2)
            for i, disc in enumerate(lista):
                id_    = disc.get("id", i)
                nome_d = disc.get("name", "—")
                prof   = disc.get("professor_name") or "Professor não informado"
                desc   = disc.get("description") or "Sem descrição."
                cor    = CORES_AVATAR[i % len(CORES_AVATAR)]
                inicial = nome_d[0].upper()

                with cols[i % 2]:
                    with st.container(border=True):
                        # Cabeçalho do card
                        st.markdown(f"""
                        <div style="display:flex;align-items:center;gap:12px;margin-bottom:8px">
                            <div style="width:36px;height:36px;border-radius:10px;background:{cor};
                                        display:flex;align-items:center;justify-content:center;
                                        font-family:'Syne',sans-serif;font-weight:800;font-size:1rem;
                                        color:#fff;flex-shrink:0">{inicial}</div>
                            <div>
                                <div class="disc-nome">{nome_d}</div>
                                <div class="disc-prof">👤 {prof}</div>
                            </div>
                        </div>
                        <div class="disc-desc" style="margin-bottom:12px">{desc[:100]}{"..." if len(desc) > 100 else ""}</div>
                        """, unsafe_allow_html=True)

                        # Botões dentro do card
                        col_e, col_d = st.columns(2)
                        if col_e.button("✏️ Editar",  key=f"edit_{id_}", use_container_width=True):
                            st.session_state.editando = disc
                            st.rerun()
                        if col_d.button("🗑️ Excluir", key=f"del_{id_}", use_container_width=True):
                            st.session_state.confirmar_delete = id_
                            st.rerun()

                        # Confirmação inline dentro do mesmo card
                        if st.session_state.confirmar_delete == id_:
                            st.warning(f"Excluir **{nome_d}**?")
                            cs, cn = st.columns(2)
                            if cs.button("✅ Sim", key=f"sim_{id_}", use_container_width=True, type="primary"):
                                ok, err = deletar_disciplina(id_)
                                if ok:
                                    st.session_state.confirmar_delete = None
                                    invalidar_cache()
                                    st.success("Excluída!")
                                    st.rerun()
                                else:
                                    st.error(f"❌ {err}")
                            if cn.button("✖ Não", key=f"nao_{id_}", use_container_width=True):
                                st.session_state.confirmar_delete = None
                                st.rerun()

        # ── Modo TABELA ──
        else:
            df = pd.DataFrame([{
                "ID":          d.get("id", ""),
                "Disciplina":  d.get("name", ""),
                "Professor":   d.get("professor_name", "—"),
                "Descrição":   d.get("description", "—"),
            } for d in lista])

            st.dataframe(df, use_container_width=True, hide_index=True)

            st.markdown("<br>", unsafe_allow_html=True)
            for disc in lista:
                id_    = disc.get("id")
                nome_d = disc.get("name", "—")
                with st.expander(f"Ações — {nome_d}"):
                    ce, cd = st.columns(2)
                    if ce.button("✏️ Editar",  key=f"te_{id_}", use_container_width=True):
                        st.session_state.editando = disc
                        st.rerun()
                    if cd.button("🗑️ Excluir", key=f"td_{id_}", use_container_width=True):
                        st.session_state.confirmar_delete = id_
                        st.rerun()

                    if st.session_state.confirmar_delete == id_:
                        st.warning(f"Tem certeza que deseja excluir **{nome_d}**?")
                        cs2, cn2 = st.columns(2)
                        if cs2.button("✅ Sim", key=f"ts_{id_}", use_container_width=True, type="primary"):
                            ok, err = deletar_disciplina(id_)
                            if ok:
                                st.session_state.confirmar_delete = None
                                invalidar_cache()
                                st.success("Excluída!")
                                st.rerun()
                            else:
                                st.error(f"❌ {err}")
                        if cn2.button("✖ Não", key=f"tn_{id_}", use_container_width=True):
                            st.session_state.confirmar_delete = None
                            st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# TAB NOVA DISCIPLINA
# ══════════════════════════════════════════════════════════════════════════════
with tab_novo:
    st.subheader("Cadastrar Nova Disciplina")

    with st.form("form_criar", clear_on_submit=True):
        col_a, col_b = st.columns(2)
        nome      = col_a.text_input("Nome da Disciplina *")
        professor = col_b.text_input("Professor Responsável")
        descricao = st.text_area("Descrição", height=130, placeholder="Descreva os objetivos, ementa ou observações...")

        salvar = st.form_submit_button("💾 Salvar Disciplina", use_container_width=True, type="primary")

        if salvar:
            if not nome.strip():
                st.warning("⚠️ O nome da disciplina é obrigatório.")
            else:
                with st.spinner("Salvando..."):
                    ok, err = criar_disciplina({
                        "name": nome.strip(),
                        "professor_name": professor.strip(),
                        "description": descricao.strip(),
                    })
                if ok:
                    invalidar_cache()
                    st.success("✅ Disciplina criada com sucesso!")
                    st.balloons()
                else:
                    st.error(f"❌ Erro ao salvar: {err}")

# ══════════════════════════════════════════════════════════════════════════════
# TAB EXPORTAR
# ══════════════════════════════════════════════════════════════════════════════
with tab_export:
    st.subheader("Exportar Disciplinas")

    if not disciplinas:
        st.info("Nenhuma disciplina disponível para exportar.")
    else:
        df_export = pd.DataFrame([{
            "ID":          d.get("id", ""),
            "Disciplina":  d.get("name", ""),
            "Professor":   d.get("professor_name", ""),
            "Descrição":   d.get("description", ""),
        } for d in disciplinas])

        st.dataframe(df_export, use_container_width=True, hide_index=True)
        st.markdown("<br>", unsafe_allow_html=True)

        col_csv, col_excel = st.columns(2)

        # CSV
        csv_bytes = df_export.to_csv(index=False).encode("utf-8")
        col_csv.download_button(
            "⬇️ Baixar CSV",
            data=csv_bytes,
            file_name="disciplinas.csv",
            mime="text/csv",
            use_container_width=True,
        )

        # Excel
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_export.to_excel(writer, index=False, sheet_name="Disciplinas")
        col_excel.download_button(
            "⬇️ Baixar Excel",
            data=buffer.getvalue(),
            file_name="disciplinas.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

# ══════════════════════════════════════════════════════════════════════════════
# PAINEL DE EDIÇÃO (aparece no rodapé quando ativo)
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.editando:
    disc = st.session_state.editando
    st.divider()
    st.subheader(f"✏️ Editando: {disc.get('name', '')}")

    with st.form("form_editar"):
        col_ea, col_eb = st.columns(2)
        nome_e = col_ea.text_input("Nome *",      value=disc.get("name", ""))
        prof_e = col_eb.text_input("Professor",   value=disc.get("professor_name", ""))
        desc_e = st.text_area("Descrição",         value=disc.get("description", ""), height=120)

        col_s, col_c = st.columns(2)
        salvar_e  = col_s.form_submit_button("💾 Salvar alterações", use_container_width=True, type="primary")
        cancelar_e = col_c.form_submit_button("✖ Cancelar",          use_container_width=True)

        if cancelar_e:
            st.session_state.editando = None
            st.rerun()

        if salvar_e:
            if not nome_e.strip():
                st.warning("⚠️ O nome é obrigatório.")
            else:
                with st.spinner("Atualizando..."):
                    ok, err = atualizar_disciplina(disc["id"], {
                        "name": nome_e.strip(),
                        "professor_name": prof_e.strip(),
                        "description": desc_e.strip(),
                    })
                if ok:
                    st.session_state.editando = None
                    invalidar_cache()
                    st.success("✅ Disciplina atualizada!")
                    st.rerun()
                else:
                    st.error(f"❌ {err}")