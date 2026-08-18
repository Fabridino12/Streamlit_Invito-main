from datetime import datetime
from zoneinfo import ZoneInfo

import requests
import streamlit as st


def notifica_telegram(risposta: str) -> None:
    """Invia la risposta a Telegram. Fallisce silenziosamente se i secrets mancano."""
    try:
        token = st.secrets["telegram"]["token"]
        chat_id = st.secrets["telegram"]["chat_id"]
    except Exception:
        return
    ora = datetime.now(ZoneInfo("Europe/Rome")).strftime("%d/%m/%Y ore %H:%M")
    testo = f"Leone ha risposto: {risposta} - {ora}"
    try:
        requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            data={"chat_id": chat_id, "text": testo},
            timeout=10,
        )
    except Exception:
        pass

# ====== CONFIG PAGINA ======
st.set_page_config(
    page_title="Invito ✨",
    page_icon="🦁",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Nasconde la sidebar di navigazione tra pagine
st.markdown(
    """
    <style>
        [data-testid="stSidebar"] { display: none; }
        [data-testid="collapsedControl"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ====== HELLO CENTRATO ======
left, center, right = st.columns([1, 3, 1])
with center:
    st.image("Gif/Hello_dog.gif", width=320)

st.markdown("<h3 style='text-align:left;'>🥰 Un invito speciale</h3>", unsafe_allow_html=True)

st.markdown("---")

# ====== IMMAGINE AGGIUNTIVA (gif animata da URL) ======
hey_there_url = "https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExNWFwbDBhZTlrdzliZmEyZHFwdDhwOThyYWFteXNrbW8yYmYxaWN5MiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/SWoXEoE1lA0uSQcF1h/giphy.gif"

st.markdown(
    f"<div style='text-align:left; margin-bottom:30px;'><img src='{hey_there_url}' width='220'></div>",
    unsafe_allow_html=True,
)


# ====== TESTO ======
st.markdown("""
<div style='text-align:left; font-size:18px'>

Buonasera Leone 🦁,<br>

Siamo lieti di informarla che, dopo un'attenta valutazione, è stata ufficialmente selezionata per un invito esclusivo: una serata in compagnia del sottoscritto.<br>

D’altronde si dice che un compleanno passato insieme sia una coincidenza… ma due fanno una prova✨<br>

In attesa di un suo gentile riscontro,<br>
le auguro una splendida serata 🌙✨

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ====== CTA BUTTONS ======
if st.session_state.get("risposta_inviata"):
    st.info("✨ Hai già risposto a questo invito 🦁")
else:
    col1, col2, col3 = st.columns([1, 2, 2])

    with col2:
        if st.button("Sì 🥰🤩, accetto egregio Capricorno"):
            st.session_state.risposta_inviata = True
            notifica_telegram("SÌ ✅")
            st.switch_page("pages/1_Si.py")

    with col3:
        if st.button("No 🤮🙅‍♀️ apprezzo il coraggio ma non mi fido"):
            st.session_state.risposta_inviata = True
            notifica_telegram("NO ❌")
            st.switch_page("pages/2_No.py")