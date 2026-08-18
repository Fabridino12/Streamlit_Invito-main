# 🦁 Invito Speciale — Streamlit App

Una web app interattiva creata con Streamlit per inviare un invito speciale. Quando il destinatario risponde, arriva una notifica immediata su Telegram.

---

## ✨ Funzionalità

- Pagina di invito con testo personalizzato e GIF animate
- Due pulsanti di risposta: **Sì 🥰** oppure **No 🙅‍♀️**
- Notifica Telegram automatica con la risposta e l'orario (fuso Europa/Roma)
- Pagine di risposta dedicate con messaggi personalizzati
- Sidebar e navigazione nascosta per un'esperienza pulita

---

## 📁 Struttura del progetto

```
Streamlit_Invito-main/
├── invito.py           # Pagina principale con l'invito e i bottoni
├── pages/
│   ├── 1_Si.py         # Pagina mostrata se accetta
│   └── 2_No.py         # Pagina mostrata se rifiuta
├── Gif/
│   └── Hello_dog.gif   # GIF animata nella pagina principale
├── .streamlit/
│   └── secrets.toml    # Solo in locale (NON caricare su GitHub)
└── README.md
```

---

## 🚀 Come eseguire in locale

**1. Installa le dipendenze:**
```bash
pip install streamlit requests
```

**2. Crea il file dei secrets** in `.streamlit/secrets.toml`:
```toml
[telegram]
token = "IL_TUO_TOKEN_BOT"
chat_id = "IL_TUO_CHAT_ID"
```

**3. Avvia l'app:**
```bash
streamlit run invito.py
```

---

## ☁️ Deploy su Streamlit Cloud

1. Carica il progetto su **GitHub** (senza `secrets.toml`)
2. Vai su [share.streamlit.io](https://share.streamlit.io) e collega il repository
3. In **Settings → Secrets** inserisci:
```toml
[telegram]
token = "IL_TUO_TOKEN_BOT"
chat_id = "IL_TUO_CHAT_ID"
```
4. Deploya — i secrets vengono caricati automaticamente all'avvio

> ⚠️ Non includere mai `secrets.toml` nel repository GitHub: contiene dati sensibili.

---

## 🤖 Configurazione bot Telegram

1. Scrivi a **[@BotFather](https://t.me/BotFather)** su Telegram e crea un nuovo bot → ottieni il **token**
2. Scrivi `/start` al tuo bot (necessario per ricevere messaggi)
3. Scrivi a **[@userinfobot](https://t.me/userinfobot)** per ottenere il tuo **chat_id**
4. Inserisci entrambi nei secrets

---

## 🛠️ Tecnologie usate

| Libreria | Utilizzo |
|---|---|
| [Streamlit](https://streamlit.io) | Framework web app |
| [Requests](https://requests.readthedocs.io) | Chiamate API Telegram |
| [ZoneInfo](https://docs.python.org/3/library/zoneinfo.html) | Fuso orario Europa/Roma |

---

## 📬 Notifica Telegram

Quando il destinatario risponde, ricevi un messaggio del tipo:

```
Leone ha risposto: SÌ ✅ - 18/08/2026 ore 20:45
```
oppure
```
Leone ha risposto: NO ❌ - 18/08/2026 ore 20:45
```
