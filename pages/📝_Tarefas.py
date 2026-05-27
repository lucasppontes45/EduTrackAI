import streamlit as st
from datetime import date
import json
import os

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
        .tarefa-atrasada { color: #e74c3c; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

# ─── Persistência em arquivo JSON ─────────────────────────────────────────────
ARQUIVO = "tarefas.json"

def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
            for t in dados:
                t["prazo"] = date.fromisoformat(t["prazo"])
            return dados
    return [
        {"titulo": "Estudar Python",          "disciplina": "Python",         "prazo": date(2026, 4, 20), "status": "Pendente"},
        {"titulo": "Finalizar CRUD",           "disciplina": "Innovation Lab", "prazo": date(2026, 5, 22), "status": "Concluída"},
    ]

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(
            [{**t, "prazo": t["prazo"].isoformat()} for t in tarefas],
            f, ensure_ascii=False, indent=2,
        )

# ─── Inicialização do estado ──────────────────────────────────────────────────
if "tarefas" not in st.session_state:
    st.session_state.tarefas = carregar_tarefas()

if "editando" not in st.session_state:
    st.session_state.editando = None   # índice da tarefa em edição

tarefas = st.session_state.tarefas

# ─── Cabeçalho ────────────────────────────────────────────────────────────────
st.title("📋 Minhas Tarefas")

# ─── Métricas gerais ──────────────────────────────────────────────────────────
hoje = date.today()
total       = len(tarefas)
concluidas  = sum(1 for t in tarefas if t["status"] == "Concluída")
atrasadas   = sum(1 for t in tarefas if t["prazo"] < hoje and t["status"] != "Concluída")
progresso   = concluidas / total if total > 0 else 0

col_m1, col_m2, col_m3 = st.columns(3)
col_m1.metric("📌 Total",      total)
col_m2.metric("✅ Concluídas", concluidas)
col_m3.metric("⚠️ Atrasadas",  atrasadas)

st.progress(progresso)
st.caption(f"{int(progresso * 100)}% das tarefas concluídas")

st.divider()

# ─── Filtros ──────────────────────────────────────────────────────────────────
col_s, col_f, col_o = st.columns([3, 1.5, 1.5])

with col_s:
    search = st.text_input("🔍 Buscar tarefa...", label_visibility="collapsed", placeholder="Buscar tarefa...")

with col_f:
    filtro_status = st.selectbox("Status", ["Todas", "Pendente", "Concluída", "Atrasada"], label_visibility="collapsed")

with col_o:
    ordenar = st.selectbox("Ordenar", ["Prazo ↑", "Prazo ↓", "Título A-Z"], label_visibility="collapsed")

# ─── Formulário: nova tarefa / edição ─────────────────────────────────────────
editando_idx = st.session_state.editando
modo_edicao  = editando_idx is not None

st.subheader("✏️ Editar Tarefa" if modo_edicao else "➕ Nova Tarefa")

tarefa_base = tarefas[editando_idx] if modo_edicao else {}

with st.form("form_tarefa", clear_on_submit=True):
    col_f1, col_f2 = st.columns(2)

    with col_f1:
        titulo     = st.text_input("Título *", value=tarefa_base.get("titulo", ""))
        disciplina = st.text_input("Disciplina", value=tarefa_base.get("disciplina", ""))

    with col_f2:
        prazo  = st.date_input("Prazo", value=tarefa_base.get("prazo", hoje))
        status = st.selectbox(
            "Status",
            ["Pendente", "Concluída"],
            index=0 if tarefa_base.get("status", "Pendente") == "Pendente" else 1,
        )

    col_b1, col_b2 = st.columns([1, 1])
    salvar   = col_b1.form_submit_button("💾 Salvar",   use_container_width=True, type="primary")
    cancelar = col_b2.form_submit_button("✖ Cancelar", use_container_width=True)

    if cancelar:
        st.session_state.editando = None
        st.rerun()

    if salvar:
        if not titulo.strip():
            st.warning("⚠️ Informe o título da tarefa.")
        else:
            nova = {"titulo": titulo.strip(), "disciplina": disciplina.strip(), "prazo": prazo, "status": status}
            if modo_edicao:
                tarefas[editando_idx] = nova
                st.session_state.editando = None
                st.success("✅ Tarefa atualizada!")
            else:
                # Verifica duplicata por título
                titulos_existentes = [t["titulo"].lower() for t in tarefas]
                if titulo.strip().lower() in titulos_existentes:
                    st.warning("⚠️ Já existe uma tarefa com esse título.")
                else:
                    tarefas.append(nova)
                    st.success("✅ Tarefa criada!")
            salvar_tarefas(tarefas)
            st.rerun()

st.divider()

# ─── Lista de tarefas ─────────────────────────────────────────────────────────
st.subheader("📂 Tarefas cadastradas")

# Filtragem
tarefas_filtradas = list(enumerate(tarefas))  # (índice_original, tarefa)

if search:
    q = search.lower()
    tarefas_filtradas = [
        (i, t) for i, t in tarefas_filtradas
        if q in t["titulo"].lower() or q in t["disciplina"].lower()
    ]

if filtro_status == "Atrasada":
    tarefas_filtradas = [(i, t) for i, t in tarefas_filtradas if t["prazo"] < hoje and t["status"] != "Concluída"]
elif filtro_status != "Todas":
    tarefas_filtradas = [(i, t) for i, t in tarefas_filtradas if t["status"] == filtro_status]

# Ordenação
if ordenar == "Prazo ↑":
    tarefas_filtradas.sort(key=lambda x: x[1]["prazo"])
elif ordenar == "Prazo ↓":
    tarefas_filtradas.sort(key=lambda x: x[1]["prazo"], reverse=True)
elif ordenar == "Título A-Z":
    tarefas_filtradas.sort(key=lambda x: x[1]["titulo"].lower())

if not tarefas_filtradas:
    st.info("Nenhuma tarefa encontrada.")
else:
    for idx_original, tarefa in tarefas_filtradas:
        atrasada = tarefa["prazo"] < hoje and tarefa["status"] != "Concluída"
        icone    = "✅" if tarefa["status"] == "Concluída" else ("⚠️" if atrasada else "📌")

        with st.expander(f"{icone} {tarefa['titulo']} — {tarefa['disciplina']}", expanded=False):
            col_i1, col_i2 = st.columns(2)
            col_i1.write(f"**Disciplina:** {tarefa['disciplina'] or '—'}")
            col_i1.write(f"**Prazo:** {tarefa['prazo'].strftime('%d/%m/%Y')}")
            col_i2.write(f"**Status:** {tarefa['status']}")

            if atrasada:
                st.error("⚠️ Essa tarefa está atrasada!")

            col_c, col_e, col_d = st.columns([2, 1, 1])

            # Checkbox para concluir/reabrir
            concluida = col_c.checkbox(
                "Marcar como concluída",
                value=tarefa["status"] == "Concluída",
                key=f"check_{idx_original}",
            )
            if concluida != (tarefa["status"] == "Concluída"):
                tarefa["status"] = "Concluída" if concluida else "Pendente"
                salvar_tarefas(tarefas)
                st.rerun()

            # Botão editar
            if col_e.button("✏️ Editar", key=f"edit_{idx_original}", use_container_width=True):
                st.session_state.editando = idx_original
                st.rerun()

            # Botão excluir
            if col_d.button("🗑️ Excluir", key=f"del_{idx_original}", use_container_width=True):
                tarefas.pop(idx_original)
                salvar_tarefas(tarefas)
                st.rerun()