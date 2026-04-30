import streamlit as st

st.set_page_config(page_title="EduTrack", page_icon="🎓", layout="wide")

st.title("🎓 EduTrack")

st.markdown("""
Bem-vindo ao sistema de gestão de estudos.

Use o menu lateral para navegar entre as páginas.
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Disciplinas", "3")

with col2:
    st.metric("Tarefas Pendentes", "5")

with col3:
    st.metric("Tarefas Concluídas", "10")

    total = len(st.session_state.get("disciplinas", []))

st.metric("Disciplinas", total)

st.divider()
st.subheader("📌 Minhas Tarefas")