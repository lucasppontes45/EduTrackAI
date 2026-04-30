import streamlit as st

# 🔥 1. GUARDA OS DADOS
if "disciplinas" not in st.session_state:
    st.session_state.disciplinas = []

st.title("Gestão de Disciplinas")

# 🔥 2. ABAS
tab_lista, tab_novo = st.tabs(["📋 Listar", "➕ Nova Disciplina"])

# 🔥 3. ABA NOVA DISCIPLINA
with tab_novo:
    st.subheader("Cadastrar Nova Disciplina")

    with st.form("form_disciplina"):
        nome = st.text_input("Nome da Disciplina")
        professor = st.text_input("Professor")
        dia = st.selectbox("Dia", ["Seg", "Ter", "Qua", "Qui", "Sex"])

        if st.form_submit_button("Salvar"):
            st.session_state.disciplinas.append({
                "Nome": nome,
                "Professor": professor,
                "Dia": dia
            })
            st.success("Disciplina salva!")

# 🔥 4. ABA LISTAR
with tab_lista:
    st.subheader("Disciplinas cadastradas")

    if len(st.session_state.disciplinas) == 0:
        st.info("Nenhuma disciplina cadastrada ainda.")
    else:
        st.dataframe(st.session_state.disciplinas)