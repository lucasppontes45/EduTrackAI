import streamlit as st
import requests
from datetime import date, datetime

# ─── Configuração da página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="Minhas Tarefas",
    page_icon="📋",
    layout="centered",
)

st.markdown("""
<style>
    .stExpander { border-radius: 10px; }
    .stProgress > div > div { border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

# ─── Configuração da API ──────────────────────────────────────────────────────
API_URL = "https://x8ki-letl-twmt.n7.xano.io/api:VSrQK43a"

def get_auth_header():
    token = st.session_state.get("token")
    if not token:
        st.error("Você não está logado. Faça login novamente.")
        st.switch_page("pages/Login.py")
        st.stop()
    return {"Authorization": f"Bearer {token}"}

def normalizar_prazo(valor):
    if not valor:
        return date.today()

    if isinstance(valor, str):
        try:
            return datetime.strptime(valor[:10], "%Y-%m-%d").date()
        except Exception:
            return date.today()

    if isinstance(valor, (int, float)):
        try:
            return datetime.fromtimestamp(valor / 1000).date()
        except Exception:
            return date.today()

    return date.today()

@st.cache_data(ttl=30, show_spinner="Buscando tarefas...")
def get_tarefas(token: str):  # ← token como parâmetro garante cache por usuário
    try:
        r = requests.get(
            f"{API_URL}/academic_tasks",
            headers={"Authorization": f"Bearer {token}"},
            timeout=10
        )
        r.raise_for_status()

        tarefas = r.json()

        for tarefa in tarefas:
            tarefa["prazo"] = normalizar_prazo(tarefa.get("due_date"))
            tarefa["status"] = tarefa.get("status") or "Pendente"
            tarefa["description"] = tarefa.get("description") or ""

        return tarefas, None

    except requests.exceptions.RequestException as e:
        return [], f"Erro ao buscar tarefas: {e}"

@st.cache_data(ttl=30, show_spinner="Buscando disciplinas...")
def get_disciplinas(token: str):  # ← token como parâmetro garante cache por usuário
    try:
        r = requests.get(
            f"{API_URL}/subjects",
            headers={"Authorization": f"Bearer {token}"},
            timeout=10
        )
        r.raise_for_status()

        disciplinas = r.json()

        return {d["id"]: d.get("name", "Sem nome") for d in disciplinas}, None

    except requests.exceptions.RequestException as e:
        return {}, f"Não foi possível carregar as disciplinas: {e}"

def criar_tarefa(payload):
    try:
        r = requests.post(
            f"{API_URL}/academic_tasks",
            json=payload,
            headers=get_auth_header(),
            timeout=10
        )
        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, f"Erro ao criar tarefa: {e}"

def atualizar_tarefa(task_id, payload):
    try:
        r = requests.patch(
            f"{API_URL}/academic_tasks/{task_id}",
            json=payload,
            headers=get_auth_header(),
            timeout=10
        )
        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, f"Erro ao atualizar tarefa: {e}"

def deletar_tarefa(task_id):
    try:
        r = requests.delete(
            f"{API_URL}/academic_tasks/{task_id}",
            headers=get_auth_header(),
            timeout=10
        )
        r.raise_for_status()
        return True, None

    except requests.exceptions.RequestException as e:
        return False, f"Erro ao deletar tarefa: {e}"

def limpar_cache():
    get_tarefas.clear()
    get_disciplinas.clear()

# ─── Estado ───────────────────────────────────────────────────────────────────
if "editando" not in st.session_state:
    st.session_state.editando = None

if "confirmar_delete" not in st.session_state:
    st.session_state.confirmar_delete = None

# ─── Carregar dados ───────────────────────────────────────────────────────────
token = st.session_state.get("token", "")
tarefas, erro_tarefas = get_tarefas(token)          # ← passa o token
disciplinas_map, erro_disciplinas = get_disciplinas(token)  # ← passa o token

if erro_tarefas:
    st.error(erro_tarefas)

if erro_disciplinas:
    st.warning(erro_disciplinas)

# ─── Cabeçalho ────────────────────────────────────────────────────────────────
st.title("📋 Minhas Tarefas")
st.caption("Gerencie suas atividades acadêmicas integradas ao banco de dados.")

# ─── Métricas ─────────────────────────────────────────────────────────────────
hoje = date.today()

total = len(tarefas)
concluidas = sum(1 for t in tarefas if t.get("status") == "Concluída")
pendentes = sum(1 for t in tarefas if t.get("status") == "Pendente")
atrasadas = sum(
    1 for t in tarefas
    if t.get("prazo") and t["prazo"] < hoje and t.get("status") != "Concluída"
)

progresso = concluidas / total if total > 0 else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("📌 Total", total)
col2.metric("📝 Pendentes", pendentes)
col3.metric("✅ Concluídas", concluidas)
col4.metric("⚠️ Atrasadas", atrasadas)

st.progress(progresso)
st.caption(f"{int(progresso * 100)}% das tarefas concluídas")

st.divider()

# ─── Filtros ──────────────────────────────────────────────────────────────────
col_s, col_f, col_o = st.columns([3, 1.5, 1.5])

with col_s:
    search = st.text_input(
        "Buscar tarefa",
        placeholder="Buscar tarefa...",
        label_visibility="collapsed"
    )

with col_f:
    filtro_status = st.selectbox(
        "Status",
        ["Todas", "Pendente", "Concluída", "Atrasada"],
        label_visibility="collapsed"
    )

with col_o:
    ordenar = st.selectbox(
        "Ordenar",
        ["Prazo ↑", "Prazo ↓", "Título A-Z"],
        label_visibility="collapsed"
    )

st.divider()

# ─── Formulário ───────────────────────────────────────────────────────────────
modo_edicao = st.session_state.editando is not None
task_id_edicao = st.session_state.editando

tarefa_em_edicao = (
    next((t for t in tarefas if t.get("id") == task_id_edicao), {})
    if modo_edicao else {}
)

st.subheader("✏️ Editar Tarefa" if modo_edicao else "➕ Nova Tarefa")

with st.form("form_tarefa", clear_on_submit=not modo_edicao):
    disciplinas_lista = list(disciplinas_map.items())
    disciplinas_nomes = [d[1] for d in disciplinas_lista]

    idx_disciplina = 0

    if modo_edicao and tarefa_em_edicao.get("subject_id") in disciplinas_map:
        nome_atual = disciplinas_map[tarefa_em_edicao["subject_id"]]
        if nome_atual in disciplinas_nomes:
            idx_disciplina = disciplinas_nomes.index(nome_atual)

    col_f1, col_f2 = st.columns(2)

    with col_f1:
        titulo = st.text_input(
            "Título *",
            value=tarefa_em_edicao.get("title", "")
        )

        if disciplinas_nomes:
            disciplina_idx = st.selectbox(
                "Disciplina",
                options=range(len(disciplinas_nomes)),
                format_func=lambda x: disciplinas_nomes[x],
                index=idx_disciplina
            )
        else:
            disciplina_idx = None
            st.warning("Cadastre uma disciplina antes de criar tarefas.")

    with col_f2:
        prazo = st.date_input(
            "Prazo",
            value=tarefa_em_edicao.get("prazo", hoje)
        )

        status = st.selectbox(
            "Status",
            ["Pendente", "Concluída"],
            index=0 if tarefa_em_edicao.get("status", "Pendente") == "Pendente" else 1
        )

    descricao = st.text_area(
        "Descrição",
        value=tarefa_em_edicao.get("description", "")
    )

    col_b1, col_b2 = st.columns(2)
    salvar = col_b1.form_submit_button(
        "💾 Salvar",
        use_container_width=True,
        type="primary"
    )
    cancelar = col_b2.form_submit_button(
        "✖ Cancelar",
        use_container_width=True
    )

    if cancelar:
        st.session_state.editando = None
        st.rerun()

    if salvar:
        if not titulo.strip():
            st.warning("Informe o título da tarefa.")
        elif not disciplinas_lista:
            st.warning("Nenhuma disciplina encontrada. Cadastre uma disciplina primeiro.")
        else:
            subject_id = disciplinas_lista[disciplina_idx][0]

            payload = {
                "title": titulo.strip(),
                "description": descricao.strip(),
                "due_date": prazo.strftime("%Y-%m-%d"),
                "status": status,
                "subject_id": subject_id
            }

            if modo_edicao:
                ok, erro = atualizar_tarefa(task_id_edicao, payload)
                if ok:
                    st.session_state.editando = None
                    limpar_cache()
                    st.success("✅ Tarefa atualizada com sucesso!")
                    st.rerun()
                else:
                    st.error(erro)
            else:
                ok, erro = criar_tarefa(payload)
                if ok:
                    limpar_cache()
                    st.success("✅ Tarefa criada com sucesso!")
                    st.rerun()
                else:
                    st.error(erro)

st.divider()

# ─── Lista de tarefas ─────────────────────────────────────────────────────────
st.subheader("📂 Tarefas cadastradas")

tarefas_filtradas = list(tarefas)

if search:
    q = search.lower()
    tarefas_filtradas = [
        t for t in tarefas_filtradas
        if q in t.get("title", "").lower()
        or q in t.get("description", "").lower()
        or q in disciplinas_map.get(t.get("subject_id"), "").lower()
    ]

if filtro_status == "Atrasada":
    tarefas_filtradas = [
        t for t in tarefas_filtradas
        if t.get("prazo") and t["prazo"] < hoje and t.get("status") != "Concluída"
    ]
elif filtro_status != "Todas":
    tarefas_filtradas = [
        t for t in tarefas_filtradas
        if t.get("status") == filtro_status
    ]

if ordenar == "Prazo ↑":
    tarefas_filtradas.sort(key=lambda x: x.get("prazo", hoje))
elif ordenar == "Prazo ↓":
    tarefas_filtradas.sort(key=lambda x: x.get("prazo", hoje), reverse=True)
elif ordenar == "Título A-Z":
    tarefas_filtradas.sort(key=lambda x: x.get("title", "").lower())

if not tarefas_filtradas:
    st.info("Nenhuma tarefa encontrada.")
else:
    for tarefa in tarefas_filtradas:
        task_id = tarefa.get("id")
        disciplina_nome = disciplinas_map.get(tarefa.get("subject_id"), "Sem disciplina")

        atrasada = (
            tarefa.get("prazo")
            and tarefa["prazo"] < hoje
            and tarefa.get("status") != "Concluída"
        )

        icone = "✅" if tarefa.get("status") == "Concluída" else ("⚠️" if atrasada else "📌")

        with st.expander(
            f"{icone} {tarefa.get('title', 'Sem título')} — {disciplina_nome}",
            expanded=False
        ):
            col_i1, col_i2 = st.columns(2)

            col_i1.write(f"**Disciplina:** {disciplina_nome}")
            col_i1.write(f"**Prazo:** {tarefa['prazo'].strftime('%d/%m/%Y')}")
            col_i2.write(f"**Status:** {tarefa.get('status')}")

            if tarefa.get("description"):
                st.write(f"**Descrição:** {tarefa.get('description')}")

            if atrasada:
                st.error("⚠️ Essa tarefa está atrasada!")

            col_c, col_e, col_d = st.columns([3, 1, 1])

            concluida_atual = tarefa.get("status") == "Concluída"

            concluida = col_c.checkbox(
                "Marcar como concluída",
                value=concluida_atual,
                key=f"check_{task_id}"
            )

            if concluida != concluida_atual:
                novo_status = "Concluída" if concluida else "Pendente"

                ok, erro = atualizar_tarefa(task_id, {"status": novo_status})

                if ok:
                    limpar_cache()
                    st.rerun()
                else:
                    st.error(erro)

            if col_e.button(
                "✏️ Editar",
                key=f"edit_{task_id}",
                use_container_width=True
            ):
                st.session_state.editando = task_id
                st.rerun()

            if col_d.button(
                "🗑️ Excluir",
                key=f"del_{task_id}",
                use_container_width=True
            ):
                st.session_state.confirmar_delete = task_id
                st.rerun()

            if st.session_state.confirmar_delete == task_id:
                st.warning(
                    f"Tem certeza que deseja excluir a tarefa **{tarefa.get('title', '')}**?"
                )

                cs, cn = st.columns(2)

                if cs.button(
                    "✅ Sim, excluir",
                    key=f"sim_{task_id}",
                    use_container_width=True,
                    type="primary"
                ):
                    ok, erro = deletar_tarefa(task_id)

                    if ok:
                        st.session_state.confirmar_delete = None
                        limpar_cache()
                        st.success("Tarefa excluída!")
                        st.rerun()
                    else:
                        st.error(erro)

                if cn.button(
                    "✖ Não",
                    key=f"nao_{task_id}",
                    use_container_width=True
                ):
                    st.session_state.confirmar_delete = None
                    st.rerun()