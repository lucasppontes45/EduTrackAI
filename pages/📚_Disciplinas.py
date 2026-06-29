import streamlit as st
import requests
import pandas as pd
import io

st.set_page_config(page_title="Disciplinas", page_icon="📚", layout="wide")

API_URL = "https://x8ki-letl-twmt.n7.xano.io/api:VSrQK43a"

if not st.session_state.get("logado") or not st.session_state.get("token"):
    st.warning("Você precisa fazer login primeiro.")
    st.switch_page("Login.py")

token = st.session_state.get("token")
user_id = st.session_state.get("user_id")

st.markdown("""
<style>
.stApp { background:#0f1117; color:#e8e8e8; }
.titulo-principal { font-size:2.4rem; font-weight:800; color:white; margin-bottom:0; }
.subtitulo { color:#6b7280; margin-bottom:2rem; }
.metric-card { background:#1a1d27; border:1px solid #2a2d3a; border-radius:16px; padding:20px; text-align:center; }
.metric-label { font-size:.75rem; text-transform:uppercase; color:#6b7280; letter-spacing:1px; }
.metric-value { font-size:2rem; font-weight:800; color:white; }
.disc-nome { font-size:1.1rem; font-weight:700; color:white; }
.disc-prof { font-size:.82rem; color:#818cf8; }
.disc-desc { font-size:.85rem; color:#9ca3af; }
footer { display:none !important; }
</style>
""", unsafe_allow_html=True)

def headers():
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }

@st.cache_data(ttl=30, show_spinner=False)
def buscar_disciplinas(token_cache, user_id_cache):
    try:
        r = requests.get(
            f"{API_URL}/subjects",
            headers={"Authorization": f"Bearer {token_cache}"},
            timeout=10
        )
        r.raise_for_status()

        dados = r.json()

        if isinstance(dados, dict):
            dados = dados.get("items") or dados.get("data") or dados.get("records") or []

        if user_id_cache:
            dados = [
                d for d in dados
                if str(d.get("user_id", "")) == str(user_id_cache)
            ]

        return dados, None

    except requests.exceptions.Timeout:
        return [], "Tempo de conexão esgotado."
    except requests.exceptions.RequestException as e:
        return [], str(e)

def criar_disciplina(nome, professor, descricao):
    try:
        payload = {
            "name": nome.strip(),
            "description": descricao.strip(),
            "professor_name": professor.strip(),
            "user_id": user_id
        }

        r = requests.post(
            f"{API_URL}/subjects",
            json=payload,
            headers=headers(),
            timeout=10
        )

        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, str(e)

def atualizar_disciplina(id_, nome, professor, descricao):
    try:
        payload = {
            "name": nome.strip(),
            "description": descricao.strip(),
            "professor_name": professor.strip(),
            "user_id": user_id
        }

        r = requests.patch(
            f"{API_URL}/subjects/{id_}",
            json=payload,
            headers=headers(),
            timeout=10
        )

        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, str(e)

def deletar_disciplina(id_):
    try:
        r = requests.delete(
            f"{API_URL}/subjects/{id_}",
            headers=headers(),
            timeout=10
        )
        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, str(e)

def limpar_cache():
    buscar_disciplinas.clear()

if "editando" not in st.session_state:
    st.session_state.editando = None

if "confirmar_delete" not in st.session_state:
    st.session_state.confirmar_delete = None

st.markdown('<p class="titulo-principal">📚 Disciplinas</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitulo">Gerencie disciplinas, professores e descrições em um só lugar.</p>', unsafe_allow_html=True)

disciplinas, erro = buscar_disciplinas(token, user_id)

total = len(disciplinas)
com_professor = sum(1 for d in disciplinas if str(d.get("professor_name", "")).strip())
sem_descricao = sum(1 for d in disciplinas if not str(d.get("description", "")).strip())

c1, c2, c3, c4 = st.columns(4)

for col, label, valor in [
    (c1, "Total", total),
    (c2, "Com Professor", com_professor),
    (c3, "Sem Descrição", sem_descricao),
    (c4, "Cobertura", f"{int(com_professor / total * 100) if total else 0}%"),
]:
    col.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{valor}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

tab_lista, tab_novo, tab_export = st.tabs(["📋 Lista", "➕ Nova Disciplina", "📤 Exportar"])

with tab_lista:
    if erro:
        st.error(f"❌ Não foi possível conectar à API: {erro}")

    elif not disciplinas:
        st.info("Nenhuma disciplina cadastrada ainda.")

    else:
        busca = st.text_input("Buscar", placeholder="🔍 Buscar disciplina, professor ou descrição...")

        lista = disciplinas

        if busca:
            q = busca.lower()
            lista = [
                d for d in lista
                if q in str(d.get("name", "")).lower()
                or q in str(d.get("professor_name", "")).lower()
                or q in str(d.get("description", "")).lower()
            ]

        st.caption(f"{len(lista)} disciplina(s) encontrada(s)")
        st.divider()

        for disc in lista:
            id_ = disc.get("id")
            nome = disc.get("name") or "Sem nome"
            professor = disc.get("professor_name") or "Professor não informado"
            descricao = disc.get("description") or "Sem descrição."

            with st.container(border=True):
                st.markdown(f"""
                <div class="disc-nome">📘 {nome}</div>
                <div class="disc-prof">👤 {professor}</div>
                <div class="disc-desc">{descricao}</div>
                """, unsafe_allow_html=True)

                e1, e2 = st.columns(2)

                if e1.button("✏️ Editar", key=f"edit_{id_}", use_container_width=True):
                    st.session_state.editando = disc
                    st.rerun()

                if e2.button("🗑️ Excluir", key=f"del_{id_}", use_container_width=True):
                    st.session_state.confirmar_delete = id_
                    st.rerun()

                if st.session_state.confirmar_delete == id_:
                    st.warning(f"Excluir **{nome}**?")
                    s1, s2 = st.columns(2)

                    if s1.button("✅ Sim", key=f"sim_{id_}", use_container_width=True):
                        ok, err = deletar_disciplina(id_)

                        if ok:
                            limpar_cache()
                            st.session_state.confirmar_delete = None
                            st.success("Disciplina excluída!")
                            st.rerun()
                        else:
                            st.error(f"❌ {err}")

                    if s2.button("✖ Não", key=f"nao_{id_}", use_container_width=True):
                        st.session_state.confirmar_delete = None
                        st.rerun()

with tab_novo:
    st.subheader("Cadastrar Nova Disciplina")

    with st.form("form_criar", clear_on_submit=True):
        col1, col2 = st.columns(2)

        nome = col1.text_input("Nome da Disciplina *")
        professor = col2.text_input("Professor Responsável")
        descricao = st.text_area(
            "Descrição",
            height=120,
            placeholder="Descreva os objetivos, ementa ou observações..."
        )

        salvar = st.form_submit_button("💾 Salvar Disciplina", use_container_width=True, type="primary")

        if salvar:
            if not nome.strip():
                st.warning("⚠️ O nome da disciplina é obrigatório.")
            else:
                with st.spinner("Salvando..."):
                    ok, err = criar_disciplina(nome, professor, descricao)

                if ok:
                    limpar_cache()
                    st.success("✅ Disciplina criada com sucesso!")
                    st.rerun()
                else:
                    st.error(f"❌ Erro ao salvar: {err}")

with tab_export:
    st.subheader("Exportar Disciplinas")

    if not disciplinas:
        st.info("Nenhuma disciplina disponível para exportar.")
    else:
        df = pd.DataFrame([{
            "ID": d.get("id", ""),
            "Disciplina": d.get("name", ""),
            "Professor": d.get("professor_name", ""),
            "Descrição": d.get("description", ""),
        } for d in disciplinas])

        st.dataframe(df, use_container_width=True, hide_index=True)

        csv_bytes = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Baixar CSV",
            data=csv_bytes,
            file_name="disciplinas.csv",
            mime="text/csv",
            use_container_width=True,
        )

        buffer = io.BytesIO()

        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="Disciplinas")

        st.download_button(
            "⬇️ Baixar Excel",
            data=buffer.getvalue(),
            file_name="disciplinas.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

if st.session_state.editando:
    disc = st.session_state.editando

    st.divider()
    st.subheader(f"✏️ Editando: {disc.get('name', '')}")

    with st.form("form_editar"):
        col1, col2 = st.columns(2)

        nome_e = col1.text_input("Nome *", value=disc.get("name", ""))
        professor_e = col2.text_input("Professor", value=disc.get("professor_name", ""))
        descricao_e = st.text_area("Descrição", value=disc.get("description", ""), height=120)

        salvar_e = st.form_submit_button("💾 Salvar alterações", use_container_width=True, type="primary")
        cancelar = st.form_submit_button("✖ Cancelar", use_container_width=True)

        if cancelar:
            st.session_state.editando = None
            st.rerun()

        if salvar_e:
            if not nome_e.strip():
                st.warning("⚠️ O nome é obrigatório.")
            else:
                ok, err = atualizar_disciplina(disc["id"], nome_e, professor_e, descricao_e)

                if ok:
                    limpar_cache()
                    st.session_state.editando = None
                    st.success("✅ Disciplina atualizada!")
                    st.rerun()
                else:
                    st.error(f"❌ {err}")