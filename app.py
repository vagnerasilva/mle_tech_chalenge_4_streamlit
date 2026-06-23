import streamlit as st
import logging
from dotenv import load_dotenv

# ========== LOGGING ==========
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - streamlit - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ========== ENVIRONMENT ==========
load_dotenv()

# ========== CONFIG ==========
st.set_page_config(
    page_title="Hello World",
    page_icon="👋",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ========== ESTILO ==========
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ========== MAIN ==========
def main():
    logger.info("🚀 Aplicação iniciada")
    
    st.markdown('<div class="main-header"><h1>👋 Hello World!</h1></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Conteúdo simples
    st.write("### Bem-vindo ao seu app Streamlit!")
    st.write("Este é um exemplo básico de aplicação com Streamlit.")
    
    # Sidebar
    st.sidebar.header("Navegação")
    page = st.sidebar.radio("Escolha uma página:", ["Home", "Sobre"])
    
    if page == "Home":
        st.write("#### 🏠 Página Principal")
        st.write("Você está na página inicial!")
        
        # Input simples
        name = st.text_input("Qual é o seu nome?")
        if name:
            st.success(f"Olá, {name}! 👋")
    
    elif page == "Sobre":
        st.write("#### ℹ️ Sobre")
        st.write("Este é um app Hello World criado com Streamlit!")
        
        # Metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Versão", "1.0.0")
        with col2:
            st.metric("Status", "Ativo ✅")
        with col3:
            st.metric("Idioma", "Português 🇧🇷")

if __name__ == "__main__":
    main()
    logger.info("✅ Aplicação finalizada")
