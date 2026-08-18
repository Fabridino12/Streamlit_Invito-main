import streamlit as st

# ====== CONFIG PAGINA ======
st.set_page_config(
    page_title="Hai rifiutato 😢",
    page_icon="🙅",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Nasconde sidebar e bottone toggle
st.markdown(
    """
    <style>
        [data-testid="stSidebar"] { display: none; }
        [data-testid="collapsedControl"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ====== CONTENUTO ======
# Personalizza questa pagina come vuoi.
st.error("😢 Peccato… il coraggio non è bastato questa volta")


sad = "https://media.giphy.com/media/VNTMx3LkpG2anXpwbr/giphy.gif"

st.markdown(
    f"<div style='text-align:center; margin-bottom:30px;'><img src='{sad}' width='320'></div>",
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style='text-align:center; font-size:18px'>
    Forse era destino… o forse no 😌😭
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

if st.button("← Torna all'invito"):
    st.switch_page("invito.py")
