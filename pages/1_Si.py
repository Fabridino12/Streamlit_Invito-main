import streamlit as st

# ====== CONFIG PAGINA ======
st.set_page_config(
    page_title="Hai accettato ✨",
    page_icon="🥰",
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
st.success("✨ Fantastico! Hai ufficialmente accettato l'invito 🦁💫")

slow_happy = "https://media.giphy.com/media/3NtY188QaxDdC/giphy.gif"
st.markdown(
    f"<div style='text-align:center; margin-bottom:30px;'><img src='{slow_happy}' width='320'></div>",
    unsafe_allow_html=True,
)

st.markdown("---")

st.markdown(
    """
    <div style='text-align:center; font-size:20px'>
    Ci vediamo presto… il destino ha appena fatto un passo avanti 😏✨
    </div>
    """,
    unsafe_allow_html=True,
)


dog_kiss = "https://media.giphy.com/media/HqRn3u6PsIoIFynans/giphy.gif"

st.markdown(
    f"<div style='text-align:center; margin-bottom:30px;'><img src='{dog_kiss}' width='320'></div>",
    unsafe_allow_html=True,
)

st.markdown("---")

if st.button("← Torna all'invito"):
    st.switch_page("invito.py")
