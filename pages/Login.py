import streamlit as st
import requests

BASE_URL = "https://x8ki-letl-twmt.n7.xano.io/api:chLnFha8"

st.set_page_config(
    page_title="EduTrack · Login",
    page_icon="🎓",
    layout="centered"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.stApp {
    background: #0b0d14;
    color: #e2e4ef;
}

.logo-area {
    text-align: center;
    margin-bottom: 36px;
    padding-top: 48px;
}
.logo-icon { font-size: 3rem; display: block; margin-bottom: 10px; }
.logo-title {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -1px;
    color: #fff;
}
.logo-title span {
    background: linear-gradient(135deg, #6366f1, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.logo-sub { font-size: 0.85rem; color: #4b5563; margin-top: 4px; }

div[data-testid="stTextInput"] label {
    font-size: 0.8rem;
    font-weight: 500;
    color: #6b7280;
    letter-spacing: 0.3px;
}
div[data-testid="stTextInput"] input {
    background: #0f1117 !important;
    border: 1px solid #1e2130 !important;
    border-radius: 12px !important;
    color: #e2e4ef !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
}
div[data-testid="stTextInput"] input:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,0.15) !important;
}

div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    border: none !important;
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    color: #fff !important;
    transition: opacity 0.2s !important;
}
div[data-testid="stButton"] button[kind="primary"]:hover { opacity: 0.88 !important; }

div[data-testid="stTabs"] button {
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    color: #4b5563 !important;
}
div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #fff !important;
    border-bottom-color: #6366f1 !important;
}
div[data-testid="stTabs"] > div:first-child {
    border-bottom: 1px solid #1e2130 !important;
    margin-bottom: 24px;
}

div[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: none !important;
    font-size: 0.85rem !important;
}

.login-footer {
    text-align: center;
    margin-top: 32px;
    font-size: 0.75rem;
    color: #1f2937;
}

footer { display: none !important; }
header { display: none !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="logo-area">
    <span class="logo-icon">🎓</span>
    <div class="logo-title">Edu<span>Track</span></div>
    <div class="logo-sub">Sistema de gestão de estudos</div>
</div>
""", unsafe_allow_html=True)

_, col, _ = st.columns([1, 2, 1])

with col:
    aba_login, aba_cadastro = st.tabs(["Entrar", "Criar conta"])

    with aba_login:
        email = st.text_input("E-mail", placeholder="seu@email.com", key="login_email")
        senha = st.text_input("Senha", placeholder="••••••••", type="password", key="login_senha")

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        if st.button("Entrar", key="btn_entrar", type="primary", use_container_width=True):
            if not email.strip() or not senha.strip():
                st.warning("Preencha e-mail e senha.")
            else:
                with st.spinner("Entrando..."):
                    try:
                        r = requests.post(
                            f"{BASE_URL}/auth/login",
                            json={
                                "email": email.strip(),
                                "password": senha
                            },
                            timeout=10
                        )

                        if r.status_code == 200:
                            dados = r.json()

                            token = (
                                dados.get("authToken")
                                or dados.get("token")
                                or dados.get("auth_token")
                            )

                            usuario = (
                                dados.get("user")
                                or dados.get("auth")
                                or dados
                            )

                            user_id = (
                                usuario.get("id")
                                or dados.get("id")
                                or dados.get("user_id")
                            )

                            # ── Limpa sessão e cache do usuário anterior ──
                            for key in ["token", "logado", "usuario", "user_id",
                                        "editando", "confirmar_delete"]:
                                st.session_state.pop(key, None)

                            st.cache_data.clear()
                            # ─────────────────────────────────────────────

                            st.session_state["token"] = token
                            st.session_state["logado"] = True
                            st.session_state["usuario"] = usuario.get("name") or email.strip()
                            st.session_state["user_id"] = user_id

                            st.success("✅ Login realizado!")
                            st.switch_page("pages/📚_Disciplinas.py")
                        else:
                            st.error("❌ E-mail ou senha inválidos.")

                    except requests.exceptions.Timeout:
                        st.error("❌ Tempo de conexão esgotado.")
                    except Exception as e:
                        st.error(f"❌ Erro: {e}")

    with aba_cadastro:
        nome = st.text_input("Nome completo", placeholder="Lucas Pereira", key="cadastro_nome")
        email_cad = st.text_input("E-mail", placeholder="seu@email.com", key="cadastro_email")
        senha_cad = st.text_input("Senha", placeholder="••••••••", type="password", key="cadastro_senha")

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

        if st.button("Criar conta", key="btn_cadastro", type="primary", use_container_width=True):
            if not nome.strip() or not email_cad.strip() or not senha_cad.strip():
                st.warning("Preencha todos os campos.")
            elif len(senha_cad) < 6:
                st.warning("A senha deve ter pelo menos 6 caracteres.")
            else:
                with st.spinner("Criando conta..."):
                    try:
                        r = requests.post(
                            f"{BASE_URL}/auth/signup",
                            json={
                                "name": nome.strip(),
                                "email": email_cad.strip(),
                                "password": senha_cad
                            },
                            timeout=10
                        )

                        if r.status_code in [200, 201]:
                            st.success("✅ Conta criada! Agora faça login.")
                        else:
                            st.error("❌ Erro ao cadastrar. Verifique os dados ou tente outro e-mail.")

                    except requests.exceptions.Timeout:
                        st.error("❌ Tempo de conexão esgotado.")
                    except Exception as e:
                        st.error(f"❌ Erro: {e}")

st.markdown(
    '<div class="login-footer">EduTrack © 2026 · Innovation Lab</div>',
    unsafe_allow_html=True
)