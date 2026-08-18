# 📘 Guida completa: creare e pubblicare un'app Streamlit con notifica Telegram

Questa guida ti accompagna **dall'inizio assoluto** alla **pubblicazione online** di un'app Streamlit che invia una notifica Telegram quando l'utente clicca un bottone.

> **Esempio concreto:** un "invito" interattivo che chiede sì/no, e quando l'utente risponde a te arriva un messaggio Telegram.

---

## 📋 Indice

1. [Prerequisiti](#1-prerequisiti)
2. [Creare la cartella del progetto](#2-creare-la-cartella-del-progetto)
3. [Creare e attivare un virtual environment (venv)](#3-creare-e-attivare-un-virtual-environment-venv)
4. [Installare Streamlit e le librerie](#4-installare-streamlit-e-le-librerie)
5. [Struttura finale del progetto](#5-struttura-finale-del-progetto)
6. [Scrivere il codice — `invito.py`](#6-scrivere-il-codice--invitopy)
7. [Le pagine di risposta — `pages/1_Si.py` e `pages/2_No.py`](#7-le-pagine-di-risposta)
8. [Il file `requirements.txt`](#8-il-file-requirementstxt)
9. [Il file `.gitignore`](#9-il-file-gitignore)
10. [Creare il bot Telegram](#10-creare-il-bot-telegram)
11. [Configurare i secrets in locale](#11-configurare-i-secrets-in-locale)
12. [Testare l'app in locale](#12-testare-lapp-in-locale)
13. [Caricare il progetto su GitHub](#13-caricare-il-progetto-su-github)
14. [Pubblicare su Streamlit Cloud](#14-pubblicare-su-streamlit-cloud)
15. [Configurare i secrets su Streamlit Cloud](#15-configurare-i-secrets-su-streamlit-cloud)
16. [Test finale](#16-test-finale)
17. [Troubleshooting](#17-troubleshooting)

---

## 1. Prerequisiti

Prima di iniziare, ti servono installati sul PC:

### Python (versione 3.9 o superiore)
- Scarica da: https://www.python.org/downloads/
- Durante l'installazione, **spunta la casella "Add Python to PATH"** (importantissima, altrimenti Windows non lo trova).
- Per verificare che sia installato, apri PowerShell e digita:
  ```powershell
  python --version
  ```
  Deve restituire qualcosa tipo `Python 3.11.x`.

### Un editor di codice
- Consiglio: **VS Code** (https://code.visualstudio.com/) — gratuito e tutti gli sviluppatori lo usano.
- In alternativa va bene anche **PyCharm Community Edition** o anche solo **Blocco note**.

### Git (lo installerai più avanti)
- Si scaricherà da https://git-scm.com/download/win al momento opportuno.

### Un account GitHub (lo creerai più avanti)
- Si crea su https://github.com/signup

---

## 2. Creare la cartella del progetto

1. Vai dove vuoi tenere il progetto (es. Desktop).
2. Crea una **cartella nuova**, ad esempio chiamata `Streamlit`.
3. Apri questa cartella in **VS Code**:
   - VS Code → menu `File` → `Open Folder…` → scegli la cartella.

A questo punto la cartella è vuota. La popoleremo nei prossimi passi.

---

## 3. Creare e attivare un virtual environment (venv)

### Cos'è un venv e perché serve

Un **virtual environment** ("ambiente virtuale", abbreviato `venv`) è una **cartella isolata** che contiene una copia di Python e tutte le librerie che installi per **questo specifico progetto**.

**Perché è importante:**
- Se installi una libreria a livello "globale" e poi su un altro progetto ti serve una versione diversa, vai in conflitto.
- Col venv ogni progetto ha le sue librerie "sue", non si pestano i piedi.
- È una buona pratica universalmente raccomandata.

### Come crearlo

1. Apri il **terminale integrato di VS Code**: menu `Terminal` → `New Terminal`. Si apre PowerShell in basso, **già posizionato nella cartella del progetto**.
2. Digita questo comando e premi Invio:
   ```powershell
   python -m venv venv
   ```
   **Spiegazione**: dice a Python di creare (`-m venv`) un nuovo ambiente virtuale dentro una cartella chiamata `venv`.

3. Aspetta qualche secondo. Quando finisce, vedi che nella sidebar di VS Code compare una nuova cartella `venv/` (non toccarla, è gestita da Python).

### Come attivare il venv

**Ogni volta che apri il progetto**, devi "entrare" nel venv per dire a PowerShell di usarlo. Comando:

```powershell
.\venv\Scripts\Activate.ps1
```

Se funziona, nella riga del terminale compare un prefisso `(venv)`, tipo:
```
(venv) PS C:\Users\...\Streamlit>
```

**Possibile errore al primo tentativo:**
Se vedi un errore tipo *"l'esecuzione di script è disabilitata in questo sistema"*, è la policy di sicurezza di Windows. Lancia **una sola volta** questo comando (sempre in PowerShell):

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Conferma con `S`, poi riprova `.\venv\Scripts\Activate.ps1`.

### Come disattivare il venv

Quando hai finito di lavorare, basta scrivere:
```powershell
deactivate
```
Il prefisso `(venv)` sparisce. Oppure chiudi semplicemente il terminale.

---

## 4. Installare Streamlit e le librerie

**Con il venv attivo** (vedi il prefisso `(venv)` nel terminale), installa Streamlit e la libreria `requests` (la useremo per chiamare l'API di Telegram):

```powershell
pip install streamlit requests
```

**Spiegazione:**
- `pip` è il gestore di pacchetti di Python (un po' come "npm" per JavaScript se conosci).
- `install` dice di installare.
- Le librerie vengono scaricate dentro il venv, non a livello globale.

Verifica che sia andato tutto bene:
```powershell
streamlit hello
```
Dovrebbe aprirsi il browser con la demo di Streamlit. Chiudi tutto (`Ctrl+C` nel terminale per fermare il server) e procediamo.

---

## 5. Struttura finale del progetto

Alla fine, la cartella dovrà essere così:

```
Streamlit/
├── venv/                       ← (creato da python -m venv)
├── .streamlit/
│   └── secrets.toml            ← credenziali Telegram (NON va su GitHub)
├── pages/
│   ├── 1_Si.py                 ← pagina mostrata dopo "Sì"
│   └── 2_No.py                 ← pagina mostrata dopo "No"
├── Gif/
│   ├── Hello_dog.gif           ← gif locale usata come hero
│   └── ... (altre gif eventuali)
├── invito.py                   ← script principale
├── requirements.txt            ← elenco librerie per Streamlit Cloud
└── .gitignore                  ← lista dei file che Git deve ignorare (va su GitHub)
```

Adesso creiamo questi file uno alla volta.

---

## 6. Scrivere il codice — `invito.py`

Questo è lo script principale, il "punto di ingresso" dell'app.

In VS Code: tasto destro nella sidebar → `New File` → chiama il file `invito.py`. Copia dentro questo contenuto e poi salva (`Ctrl+S`).

```python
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

# ====== HERO CENTRATO ======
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

D'altronde si dice che una volta sia una coincidenza… ma due iniziano già a sembrare un segno del destino ✨<br>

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
```

### Spiegazione blocco per blocco

#### a) Gli import (righe iniziali)

```python
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
import streamlit as st
```

- `datetime`: per ottenere data e ora correnti.
- `ZoneInfo`: per dire "voglio l'ora di Roma" (Streamlit Cloud gira in UTC, dovremmo convertire).
- `requests`: per fare chiamate HTTP (verso l'API Telegram).
- `streamlit as st`: la libreria principale. Per convenzione si abbrevia in `st`.

#### b) La funzione `notifica_telegram`

```python
def notifica_telegram(risposta: str) -> None:
    try:
        token = st.secrets["telegram"]["token"]
        chat_id = st.secrets["telegram"]["chat_id"]
    except Exception:
        return
    ...
```

- Legge il TOKEN e il CHAT_ID dai **secrets** di Streamlit (non sono nel codice — sicurezza!).
- Se i secrets non sono configurati (es. test locale senza file), la funzione esce senza fare nulla. Così l'app non crasha.
- Poi compone un messaggio tipo `"Leone ha risposto: SÌ ✅ - 27/05/2026 ore 14:32"`.
- E lo invia all'API di Telegram tramite `requests.post()`.
- Il `try/except` finale evita che, se Telegram è giù, l'app crashi.

#### c) `st.set_page_config(...)`

```python
st.set_page_config(
    page_title="Invito ✨",
    page_icon="🦁",
    layout="centered",
    initial_sidebar_state="collapsed",
)
```

Configura aspetti generici della pagina:
- `page_title`: il titolo nella tab del browser.
- `page_icon`: la favicon.
- `layout="centered"`: il contenuto sta in colonna stretta al centro (alternativa: `"wide"`).
- `initial_sidebar_state="collapsed"`: la sidebar di navigazione tra pagine parte chiusa.

#### d) Il CSS per nascondere la sidebar

```python
st.markdown(
    """
    <style>
        [data-testid="stSidebar"] { display: none; }
        [data-testid="collapsedControl"] { display: none; }
    </style>
    """,
    unsafe_allow_html=True,
)
```

`st.markdown(unsafe_allow_html=True)` permette di iniettare HTML/CSS personalizzato. Qui nascondiamo del tutto la sidebar (di default Streamlit mette una sidebar con elenco delle pagine — non vogliamo che l'utente possa saltare alla pagina di risposta senza cliccare).

#### e) Hero centrato con `st.columns`

```python
left, center, right = st.columns([1, 3, 1])
with center:
    st.image("Gif/Hello_dog.gif", width=320)
```

`st.columns([1, 3, 1])` crea tre colonne con proporzioni 1:3:1 (la centrale è 3 volte più larga delle laterali). Mettendo l'immagine nella colonna centrale, otteniamo l'effetto "centrato".

Il path **`"Gif/Hello_dog.gif"`** è relativo: cerca la cartella `Gif` dentro la stessa cartella dello script. Funziona sia in locale che su Streamlit Cloud.

#### f) GIF da URL

```python
hey_there_url = "https://..."
st.markdown(
    f"<div style='text-align:left; margin-bottom:30px;'><img src='{hey_there_url}' width='220'></div>",
    unsafe_allow_html=True,
)
```

Streamlit a volte (a seconda della versione) "stringe" l'animazione delle GIF locali servite via `st.image`. Per sicurezza, qui usiamo un tag HTML `<img>` puntato direttamente all'URL di Giphy: il browser scarica e renderizza la GIF in modo nativo, senza passare per Streamlit.

`margin-bottom:30px` aggiunge spazio sotto la gif.

#### g) Il testo dell'invito

```python
st.markdown("""
<div style='text-align:left; font-size:18px'>
Buonasera Leone 🦁,<br>
...
</div>
""", unsafe_allow_html=True)
```

Niente di esotico: HTML con `<br>` per le interruzioni di riga e `font-size:18px` per far leggere bene.

#### h) I bottoni — la parte più importante

```python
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
```

**Concetti chiave:**

- **`st.session_state`** è un "dizionario" che persiste tra reload della pagina (finché l'utente non chiude la tab del browser). Lo usiamo per ricordare se ha già risposto.
- **`st.session_state.get("risposta_inviata")`** restituisce `None` la prima volta (perché la chiave non esiste). Poi diventa `True` dopo il primo click. Con questo `if/else` evitiamo il **doppio click**: se ha già risposto, i bottoni scompaiono e compare un messaggio "Hai già risposto".
- **`st.button(...)`** restituisce `True` solo nel run in cui l'utente l'ha appena cliccato.
- **`notifica_telegram(...)`** invia il messaggio.
- **`st.switch_page("pages/1_Si.py")`** cambia pagina. Streamlit ricarica e mostra il file specificato. Il path è relativo allo script principale.

> **Nota:** la deduplicazione via `session_state` funziona finché l'utente non apre l'app in una nuova tab/browser/dispositivo. Per una dedup "vera" servirebbe un database; per un invito personale è più che sufficiente.

---

## 7. Le pagine di risposta

Streamlit ha un sistema "magico" di multi-pagina: **basta creare una cartella `pages/` accanto allo script principale**, e ogni file `.py` dentro diventa automaticamente una pagina secondaria.

### Crea la cartella e i file

In VS Code, click destro nella sidebar → `New Folder` → nome `pages`.
Poi dentro `pages/`, crea due file: `1_Si.py` e `2_No.py`.

> **Perché iniziano con un numero?** Streamlit usa il nome del file per ordinare le pagine alfabeticamente nella sidebar. Mettere `1_` e `2_` davanti garantisce l'ordine.

### `pages/1_Si.py`

```python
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
st.success("✨ Fantastico! Hai ufficialmente accettato l'invito 🦁💫")

# Prima gif (animata via URL diretto Giphy)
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

# Seconda gif (animata via URL diretto Giphy)
dog_kiss = "https://media.giphy.com/media/HqRn3u6PsIoIFynans/giphy.gif"
st.markdown(
    f"<div style='text-align:center; margin-bottom:30px;'><img src='{dog_kiss}' width='320'></div>",
    unsafe_allow_html=True,
)

st.markdown("---")

if st.button("← Torna all'invito"):
    st.switch_page("invito.py")
```

### `pages/2_No.py`

```python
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
st.error("😢 Peccato… il coraggio non è bastato questa volta")

# Gif animata via URL diretto Giphy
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
```

### Spiegazione

Ogni pagina è uno script Python a sé stante. Ripete il `set_page_config` e il CSS per nascondere la sidebar (sono impostazioni "per-pagina"). Poi mostra il messaggio appropriato. Il bottone `Torna all'invito` riporta alla pagina principale.

`st.success(...)` mostra un riquadro verde, `st.error(...)` uno rosso. Sono "scorciatoie" predefinite di Streamlit per messaggi tipici.

### Come ricavare l'URL diretto di una gif Giphy

Streamlit con `st.image("gif_locale.gif")` **spesso non riproduce l'animazione** (mostra solo il primo frame). Per essere sicuri che la gif si animi, conviene usare un tag HTML `<img>` con l'URL diretto del file `.gif`.

Su Giphy l'URL del browser non è quello del file vero. Si trasforma così:

| Tipo di URL | Esempio | Va bene? |
|---|---|---|
| Pagina Giphy (URL del browser) | `https://giphy.com/gifs/3NtY188QaxDdC` | ❌ è una pagina HTML |
| Pagina Giphy con slug descrittivo | `https://giphy.com/gifs/love-i-you-HqRn3u6PsIoIFynans` | ❌ idem |
| **URL diretto del file gif** | `https://media.giphy.com/media/HqRn3u6PsIoIFynans/giphy.gif` | ✅ è il file vero |

**Regola pratica per costruirlo:**

1. Apri la pagina della gif su giphy.com.
2. Guarda l'URL nella barra: `https://giphy.com/gifs/<roba-con-trattini>-<ID>`.
3. Prendi **solo l'ID** (l'ultima parte alfanumerica, dopo l'ultimo trattino).
4. Costruisci: `https://media.giphy.com/media/<ID>/giphy.gif`.

**Verifica al volo:** incolla il tuo URL nella barra del browser. Se vedi **solo la gif animata** su sfondo neutro, è giusto. Se vedi la pagina Giphy con titoli/share, è sbagliato.

### ⚠️ Trappolone: il `with col:` riusato

Quando crei colonne con `st.columns(...)`, Streamlit **disegna fisicamente la riga di colonne in quel punto della pagina**. Se più tardi nel codice riusi `with col:` per aggiungere altro contenuto, **NON va dove ti aspetti** (sotto il codice successivo): va dentro la colonna originale, in cima.

**Esempio sbagliato:**
```python
left, center, right = st.columns([1, 3, 1])
with center:
    st.image("gif1.png")           # finisce nella riga di colonne in cima

st.markdown("Un testo qui in mezzo")  # va sotto la riga di colonne

with center:                        # ⚠️ riusa center → finisce in cima!
    st.image("gif2.png")           # appare incollata sotto gif1, NON sotto al testo
```

**Risultato visivo:**
```
┌─────┬─────────┬─────┐
│     │  gif1   │     │   ← colonna center in cima
│     │  gif2   │     │   ← anche gif2 finisce qui
└─────┴─────────┴─────┘
Un testo qui in mezzo       ← testo da solo, fuori posto
```

**Soluzione corretta:** crea un **nuovo gruppo di colonne** ogni volta che vuoi una riga centrata in un punto diverso della pagina:

```python
left, center, right = st.columns([1, 3, 1])
with center:
    st.image("gif1.png")

st.markdown("Un testo qui in mezzo")

left2, center2, right2 = st.columns([1, 3, 1])  # NUOVE colonne sotto il testo
with center2:
    st.image("gif2.png")
```

In alternativa, per centrare un'immagine puoi anche evitare del tutto `st.columns` e usare HTML inline:

```python
st.markdown(
    f"<div style='text-align:center;'><img src='{url}' width='320'></div>",
    unsafe_allow_html=True,
)
```

Questo è il metodo usato in `pages/1_Si.py` e `pages/2_No.py`: niente colonne, solo `<div>` con `text-align:center` — più semplice e meno trappoloni.

---

## 8. Il file `requirements.txt`

Crea un file `requirements.txt` nella cartella principale con questo contenuto:

```
streamlit
requests
```

**A cosa serve:** è la "lista della spesa" delle librerie che il progetto usa. Streamlit Cloud lo legge quando pubblica l'app online e installa automaticamente queste librerie sul server.

Se in futuro usi altre librerie (es. `pandas`, `numpy`, `pillow`), le aggiungi una per riga.

---

## 9. Il file `.gitignore`

Crea un file `.gitignore` (sì, comincia con un punto) con questo contenuto:

```
__pycache__/
*.pyc
.venv/
venv/
.env
.DS_Store
.streamlit/secrets.toml
```

**A cosa serve:** dice a Git **quali file NON caricare su GitHub**. In particolare:
- `venv/`: l'ambiente virtuale è enorme e va ricreato su ogni macchina, non si condivide.
- `.streamlit/secrets.toml`: contiene il TOKEN del bot. **Mai su GitHub.**
- `__pycache__/`, `*.pyc`: file temporanei generati da Python.

---

## 10. Creare il bot Telegram

### Step 1 — Crea il bot con BotFather

1. Apri Telegram → barra di ricerca → cerca **`BotFather`** (con la spunta blu di verifica ✓).
   - Link diretto: https://t.me/BotFather
2. Premi `Start` (o scrivi `/start`).
3. Scrivi `/newbot`.
4. Lui ti chiede un **nome** (visibile in chat). Es. `Invito Leone Bot`.
5. Lui ti chiede un **username**. Deve **finire con `bot`** ed essere unico. Es. `invito_leone_bot`.
6. BotFather ti dà un messaggio con il **TOKEN**, una stringa tipo:
   ```
   8963297960:AAGYGYuPeOkASaZVUNNXE_mSvyszo5oKmDg
   ```
   ⚠️ **Tienitelo stretto, è la "password" del bot.** Salvalo temporaneamente in una nota.

### Step 2 — Ottieni il TUO chat_id

1. Cerca su Telegram **`@userinfobot`** (anche con spunta blu).
2. Premi `Start`.
3. Lui risponde con qualcosa tipo:
   ```
   Id: 123456789
   First: Fabrizio
   ```
   Il numero accanto a `Id:` è il tuo **chat_id**. È **solo un numero** (no due punti, no lettere).

### Step 3 — Sblocca il bot

Per ricevere messaggi dal bot, **devi iniziare la conversazione tu**:
1. Cerca il bot per username (es. `@invito_leone_bot`).
2. Premi `Start`.

Senza questo step, Telegram impedisce al bot di scriverti.

---

## 11. Configurare i secrets in locale

Streamlit ha un sistema "secrets" per tenere credenziali fuori dal codice. Si configura con un file `.streamlit/secrets.toml`.

1. In VS Code, click destro nella sidebar → `New Folder` → nome `.streamlit` (con il punto davanti).
2. Dentro, crea un nuovo file `secrets.toml`.
3. Incolla questo contenuto, **sostituendo i due valori** con quelli veri:

```toml
[telegram]
token = "8963297960:AAGYGYuPeOkASaZVUNNXE_mSvyszo5oKmDg"
chat_id = "123456789"
```

**Attenzione ai dettagli:**
- Il `token` ha **i due punti** e una lunga stringa con lettere e numeri.
- Il `chat_id` è **solo un numero** (anche se sta tra virgolette).
- Entrambi i valori vanno **tra virgolette**.

⚠️ **NON caricare questo file su GitHub.** Il `.gitignore` lo esclude già, ma se per qualche motivo carichi i file a mano sul sito di GitHub, **non trascinare la cartella `.streamlit/`**.

---

## 12. Testare l'app in locale

Con il venv attivo nel terminale, lancia:

```powershell
streamlit run invito.py
```

Streamlit avvia un server locale e apre il browser su `http://localhost:8501`. Vedi l'app.

**Test che dovresti fare:**
1. La gif `Hello_dog.gif` si vede (significa che il path relativo funziona).
2. La gif `Hey_there` si anima (perché viene da URL).
3. I bottoni sono visibili.
4. Cliccando "Sì" o "No":
   - Devi ricevere un messaggio Telegram sul telefono.
   - L'app passa alla pagina di risposta.
5. Tornando indietro con "← Torna all'invito", i bottoni dovrebbero essere sostituiti da "Hai già risposto" (deduplicazione).

Per fermare il server: nel terminale premi `Ctrl+C`.

---

## 13. Caricare il progetto su GitHub

Ci sono due modi: **da riga di comando con Git** (più pulito, più professionale, ma richiede installazione di Git e qualche comando) oppure **drag-and-drop dal sito GitHub** (più semplice, ma manuale).

### Metodo "drag-and-drop" (semplice)

1. Vai su https://github.com → login.
2. In alto a destra clicca il `+` → **New repository**.
3. **Repository name**: scegli un nome, es. `Streamlit_Invito`.
4. Lascia **Public** (richiesto per Streamlit Cloud gratuito).
5. **Non spuntare** "Add a README" o ".gitignore" (li abbiamo già).
6. Clicca **Create repository**.

Nella pagina del repo vuoto:
1. Clicca il link **"uploading an existing file"** (al centro pagina).
2. **Trascina** dentro il box di upload:
   - `invito.py`
   - `requirements.txt`
   - `.gitignore`
   - Le cartelle `pages/` e `Gif/`
3. ⚠️ **NON trascinare** `venv/` né `.streamlit/`.
4. Scendi e clicca **Commit changes**.

Quando dovrai aggiornare un file (es. modifiche al codice):
1. Clicca sul file dentro il repo.
2. Icona matita ✏️ in alto a destra.
3. Modifica/incolla nuovo contenuto.
4. Scendi → **Commit changes**.

### Metodo "git da terminale" (più avanzato, opzionale)

Se vuoi imparare il modo "vero", installa Git da https://git-scm.com/download/win e poi nel terminale del progetto (con venv attivo, ma anche senza):

```powershell
git init
git add .
git commit -m "Versione iniziale"
git branch -M main
git remote add origin https://github.com/TUO_USERNAME/Streamlit_Invito.git
git push -u origin main
```

(La prima volta GitHub ti chiederà di autenticarti.)

Per modifiche successive:
```powershell
git add .
git commit -m "descrizione modifica"
git push
```

---

## 14. Pubblicare su Streamlit Cloud

1. Vai su https://share.streamlit.io
2. Clicca **Sign in** → **Continue with GitHub** → autorizza Streamlit ad accedere ai tuoi repo.
3. Una volta dentro, clicca **Create app** (in alto a destra) → **Deploy a public app from GitHub**.
4. Compila il form:
   - **Repository**: `TUO_USERNAME/Streamlit_Invito`
   - **Branch**: `main`
   - **Main file path**: `invito.py`
   - **App URL (opzionale)**: scegli un nome carino, es. `invito-leone` → diventerà `https://invito-leone.streamlit.app`
5. Clicca **Deploy!**.

Aspetta 1-2 minuti. L'app si avvia. Vedrai i log a destra, e quando appare "You can now view your Streamlit app…" è online.

**Al momento la notifica Telegram NON funzionerà**: l'app online non ha i secrets. Andiamo al prossimo step.

---

## 15. Configurare i secrets su Streamlit Cloud

Il file `.streamlit/secrets.toml` esiste solo sul tuo PC. Sull'app online devi configurare gli stessi valori sul pannello di Streamlit Cloud.

1. Su https://share.streamlit.io, trova la tua app nella lista.
2. Clicca i **tre puntini `⋯`** accanto al nome dell'app → **Settings**.
3. Vai alla tab **Secrets**.
4. Nell'editor di testo, incolla **lo stesso identico contenuto** del file locale:
   ```toml
   [telegram]
   token = "8963297960:AAGYGYuPeOkASaZVUNNXE_mSvyszo5oKmDg"
   chat_id = "123456789"
   ```
5. Clicca **Save**.

Streamlit Cloud rilancia l'app automaticamente con i secrets aggiornati. Dopo ~30 secondi è pronto.

---

## 16. Test finale

1. Apri l'URL della tua app online (es. `https://invito-leone.streamlit.app`) **da un altro dispositivo** (telefono, PC di amici, modalità in incognito, ecc.).
2. Clicca un bottone.
3. **Sul tuo Telegram dovrebbe arrivare il messaggio** "Leone ha risposto: SÌ ✅ - 27/05/2026 ore 14:32".
4. La pagina della risposta deve mostrare il messaggio appropriato.

Se funziona: **invia l'URL a Leone via messaggio.** 🎉

---

## 17. Troubleshooting

### "ImportError: No module named 'streamlit'" quando lancio in locale
Hai dimenticato di attivare il venv prima di lanciare `streamlit run`. Riattivalo con `.\venv\Scripts\Activate.ps1`.

### "L'esecuzione di script è disabilitata" quando attivo il venv
Lancia una sola volta: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`, conferma con `S`, poi riprova.

### La GIF locale non si vede su Streamlit Cloud
Probabilmente hai usato un path assoluto tipo `C:\Users\...`. Usa solo path **relativi**, es. `"Gif/Hello_dog.gif"`. E assicurati che la cartella `Gif/` sia stata caricata su GitHub.

### Il bot Telegram non mi scrive
- Controlla che TOKEN e CHAT_ID siano corretti (non invertiti!).
- Hai premuto `Start` al tuo bot per primo? Se no, fallo.
- Su Streamlit Cloud i secrets sono configurati nel pannello?
- Aspetta 30 secondi dopo aver salvato i secrets, l'app si riavvia.

### Il messaggio "Hai già risposto" appare ma volevo testare di nuovo
Apri l'app in **modalità in incognito** del browser, oppure cancella i cookie del sito. Il `session_state` è legato alla sessione del browser.

### Errore "TomlDecodeError" su Streamlit Cloud
Hai sbagliato la sintassi nei secrets. Devono essere:
```toml
[telegram]
token = "..."
chat_id = "..."
```

Bisogna scrivere [telegram]
Senza virgole, scritto dentro le virgolette, senza spazi prima dell'`=`.

### Errore "module 'zoneinfo' has no attribute"
Solo su Python < 3.9. Devi aggiornare Python (3.9+ è richiesto).

---

## 🎉 Fine

Adesso hai un'app Streamlit pubblica, con multi-pagina, integrazione Telegram e secrets gestiti correttamente. Da qui puoi:
- Personalizzare il testo, le gif, i colori.
- Aggiungere altre pagine.
- Loggare le risposte anche su Google Sheets (se vuoi tenere uno storico).
- Aggiungere protezioni (es. un codice di accesso prima di vedere l'invito).

Buon divertimento! 🦁✨
