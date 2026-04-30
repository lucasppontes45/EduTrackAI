import streamlit as st

st.title("Minhas Tarefas")

col1, col2 = st.columns([3, 1])

with col1:
    search = st.text_input("Buscar tarefa...")

with col2:
    filtro = st.selectbox("Status", ["Todas", "Pendente", "Concluída"])

st.divider()

# 🔥 EXPANDER
with st.expander("📌 Tarefa: Estudar Python", expanded=True):
    st.write("Disciplina: Python")
    st.write("Prazo: 20/04/2026")
    st.checkbox("Marcar como concluída")