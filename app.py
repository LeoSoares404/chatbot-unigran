import streamlit as st
import sys
import os
import pandas as pd
from datetime import datetime

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from chatbot import ChatbotUNIGRAN
from utils import classificar_confianca

st.set_page_config(
    page_title="Chatbot UNIGRAN",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&family=Montserrat:wght@700;800&display=swap');

* { font-family: 'Roboto', sans-serif; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #f0f4f8 !important;
    color: #1a1a2e !important;
}

[data-testid="stHeader"] {
    background-color: #003087 !important;
}

[data-testid="stSidebar"] {
    background-color: #003087 !important;
    border-right: 4px solid #F5A800 !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.header-container {
    background: linear-gradient(135deg, #003087 0%, #1565C0 100%);
    padding: 30px 20px 20px 20px;
    border-radius: 0 0 20px 20px;
    margin-bottom: 20px;
    border-bottom: 5px solid #F5A800;
    text-align: center;
}

.titulo-unigran {
    font-family: 'Montserrat', sans-serif;
    color: #ffffff;
    font-size: 2.4rem;
    font-weight: 800;
    letter-spacing: 2px;
    margin: 0;
    text-shadow: 2px 2px 8px rgba(0,0,0,0.3);
}

.titulo-unigran span {
    color: #F5A800;
}

.subtitulo-unigran {
    color: #cce0ff;
    font-size: 0.9rem;
    letter-spacing: 2px;
    margin-top: 6px;
    font-weight: 500;
}

.status-bar {
    background: rgba(255,255,255,0.15);
    border-radius: 20px;
    padding: 4px 16px;
    font-size: 0.75rem;
    color: #F5A800;
    display: inline-block;
    margin-top: 8px;
    border: 1px solid #F5A800;
}

/* Mensagens */
[data-testid="stChatMessage"] {
    background-color: #ffffff !important;
    border: 1px solid #e0e8f0 !important;
    border-radius: 12px !important;
    margin-bottom: 10px !important;
    box-shadow: 0 2px 8px rgba(0,48,135,0.08) !important;
}

/* Input */
[data-testid="stChatInputTextArea"] {
    background-color: #ffffff !important;
    color: #003087 !important;
    border: 2px solid #003087 !important;
    border-radius: 12px !important;
    font-family: 'Roboto', sans-serif !important;
}

[data-testid="stChatInputSubmitButton"] svg {
    fill: #003087 !important;
}

/* Botões */
.stButton > button {
    background-color: #F5A800 !important;
    color: #003087 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    font-family: 'Roboto', sans-serif !important;
    letter-spacing: 1px !important;
    transition: all 0.2s !important;
    padding: 8px 20px !important;
}

.stButton > button:hover {
    background-color: #e09600 !important;
    box-shadow: 0 4px 15px rgba(245,168,0,0.4) !important;
    transform: translateY(-1px) !important;
}

/* Métricas */
[data-testid="stMetric"] {
    background-color: rgba(255,255,255,0.15) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    border-radius: 10px !important;
    padding: 12px !important;
}

[data-testid="stMetricValue"] {
    color: #F5A800 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricLabel"] {
    color: #cce0ff !important;
    font-size: 11px !important;
    letter-spacing: 1px !important;
}

/* Barra de confiança */
.confianca-container {
    margin: 8px 0;
    padding: 10px 14px;
    background: #f8faff;
    border: 1px solid #e0e8f0;
    border-left: 4px solid #003087;
    border-radius: 8px;
    font-size: 12px;
}

.confianca-label {
    color: #003087;
    font-weight: 600;
    margin-bottom: 6px;
}

.confianca-bar-bg {
    background: #e0e8f0;
    border-radius: 10px;
    height: 10px;
    width: 100%;
}

.confianca-bar-fill {
    height: 10px;
    border-radius: 10px;
    transition: width 0.5s ease;
}

.tag-badge {
    display: inline-block;
    padding: 3px 10px;
    background: #003087;
    border-radius: 20px;
    font-size: 11px;
    color: #ffffff;
    margin-top: 6px;
    font-weight: 500;
}

/* Divider */
hr { border-color: rgba(255,255,255,0.2) !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #f0f4f8; }
::-webkit-scrollbar-thumb { background: #003087; border-radius: 10px; }

/* Sidebar título */
.sidebar-titulo {
    font-family: 'Montserrat', sans-serif;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #F5A800 !important;
    margin-bottom: 4px;
}

/* Download button */
[data-testid="stDownloadButton"] button {
    background-color: #F5A800 !important;
    color: #003087 !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    width: 100% !important;
}

/* DataFrame */
[data-testid="stDataFrame"] {
    border-radius: 8px !important;
    overflow: hidden !important;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def carregar_chatbot():
    return ChatbotUNIGRAN("data/conhecimento.json")

chatbot = carregar_chatbot()

if "historico" not in st.session_state:
    st.session_state.historico = []
    st.session_state.historico.append({
        "autor": "bot",
        "mensagem": "Olá! Sou o assistente virtual da UNIGRAN 🎓 Como posso te ajudar hoje?",
        "confianca": None,
        "tag": None,
        "hora": datetime.now().strftime("%H:%M:%S")
    })

if "estatisticas" not in st.session_state:
    st.session_state.estatisticas = {
        "total_perguntas": 0,
        "confianca_media": 0.0,
        "tags_usadas": {},
        "historico_confianca": []
    }

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<div class='sidebar-titulo'>[ PAINEL ]</div>", unsafe_allow_html=True)
    st.divider()

    stats = st.session_state.estatisticas
    total = stats["total_perguntas"]
    media = stats["confianca_media"]

    st.metric("PERGUNTAS", total)
    st.metric("CONFIANÇA MÉDIA", f"{media:.1f}%")

    if stats["tags_usadas"]:
        tag_top = max(stats["tags_usadas"], key=stats["tags_usadas"].get)
        st.metric("TAG MAIS USADA", tag_top)

    st.divider()

    if stats["historico_confianca"]:
        st.markdown("<p style='color:#F5A800; font-size:12px; font-weight:700;'>HISTÓRICO DE CONFIANÇA</p>", unsafe_allow_html=True)
        df_conf = pd.DataFrame({
            "Pergunta": range(1, len(stats["historico_confianca"]) + 1),
            "Confiança (%)": stats["historico_confianca"]
        })
        st.line_chart(df_conf.set_index("Pergunta"), color="#F5A800")

    st.divider()

    if total > 0:
        registros = [
            {
                "Hora": m["hora"],
                "Autor": m["autor"],
                "Mensagem": m["mensagem"],
                "Confiança (%)": m["confianca"] if m["confianca"] else "",
                "Tag": m["tag"] if m["tag"] else ""
            }
            for m in st.session_state.historico
        ]
        df_export = pd.DataFrame(registros)
        csv = df_export.to_csv(index=False, encoding="utf-8-sig")
        st.download_button(
            label="⬇ EXPORTAR CSV",
            data=csv,
            file_name=f"chat_unigran_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv"
        )

    st.divider()

    if stats["tags_usadas"]:
        st.markdown("<p style='color:#F5A800; font-size:12px; font-weight:700;'>FREQUÊNCIA POR TAG</p>", unsafe_allow_html=True)
        df_tags = pd.DataFrame(
            list(stats["tags_usadas"].items()),
            columns=["Tag", "Usos"]
        ).sort_values("Usos", ascending=False)
        st.dataframe(df_tags, hide_index=True, use_container_width=True)

    st.divider()

    if st.button("⟳ LIMPAR SESSÃO"):
        st.session_state.historico = []
        st.session_state.estatisticas = {
            "total_perguntas": 0,
            "confianca_media": 0.0,
            "tags_usadas": {},
            "historico_confianca": []
        }
        st.session_state.historico.append({
            "autor": "bot",
            "mensagem": "Olá! Sou o assistente virtual da UNIGRAN 🎓 Como posso te ajudar hoje?",
            "confianca": None,
            "tag": None,
            "hora": datetime.now().strftime("%H:%M:%S")
        })
        st.rerun()

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class='header-container'>
    <div class='titulo-unigran'>🎓 Chatbot <span>UNIGRAN</span></div>
    <div class='subtitulo-unigran'>CENTRO UNIVERSITÁRIO DA GRANDE DOURADOS // ASSISTENTE VIRTUAL v1.0</div>
    <div class='status-bar'>● SISTEMA ONLINE | MODELO: paraphrase-multilingual-MiniLM-L12-v2</div>
</div>
""", unsafe_allow_html=True)


# ─── Barra de confiança ───────────────────────────────────────────────────────
def render_confianca(confianca: float, tag: str):
    info = classificar_confianca(confianca)
    if info["cor"] == "green":
        cor = "#28a745"
    elif info["cor"] == "orange":
        cor = "#F5A800"
    else:
        cor = "#dc3545"

    st.markdown(f"""
    <div class='confianca-container'>
        <div class='confianca-label'>CONFIANÇA: {info['label']} — {confianca}%</div>
        <div class='confianca-bar-bg'>
            <div class='confianca-bar-fill' style='width:{confianca}%; background:{cor};'></div>
        </div>
        <span class='tag-badge'>📌 {tag}</span>
    </div>
    """, unsafe_allow_html=True)


# ─── Histórico ────────────────────────────────────────────────────────────────
for msg in st.session_state.historico:
    if msg["autor"] == "usuario":
        with st.chat_message("user"):
            st.write(msg["mensagem"])
            st.markdown(f"<span style='color:#aaa; font-size:10px;'>{msg.get('hora','')}</span>", unsafe_allow_html=True)
    else:
        with st.chat_message("assistant", avatar="🎓"):
            st.write(msg["mensagem"])
            if msg["confianca"] is not None:
                render_confianca(msg["confianca"], msg["tag"])
            st.markdown(f"<span style='color:#aaa; font-size:10px;'>{msg.get('hora','')}</span>", unsafe_allow_html=True)


# ─── Input ────────────────────────────────────────────────────────────────────
pergunta = st.chat_input("Digite sua pergunta sobre a UNIGRAN...")

if pergunta:
    hora_atual = datetime.now().strftime("%H:%M:%S")

    st.session_state.historico.append({
        "autor": "usuario",
        "mensagem": pergunta,
        "confianca": None,
        "tag": None,
        "hora": hora_atual
    })

    with st.spinner("Processando..."):
        resultado = chatbot.responder(pergunta)

    stats = st.session_state.estatisticas
    stats["total_perguntas"] += 1
    stats["historico_confianca"].append(resultado["confianca"])
    stats["confianca_media"] = sum(stats["historico_confianca"]) / len(stats["historico_confianca"])
    tag = resultado["tag"]
    stats["tags_usadas"][tag] = stats["tags_usadas"].get(tag, 0) + 1

    st.session_state.historico.append({
        "autor": "bot",
        "mensagem": resultado["resposta"],
        "confianca": resultado["confianca"],
        "tag": resultado["tag"],
        "hora": datetime.now().strftime("%H:%M:%S")
    })

    st.rerun()