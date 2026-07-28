import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(page_title="blkn.lachiti", page_icon="⛧", layout="wide", initial_sidebar_state="collapsed")

DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    d = {
        "titlu": "blkn.lachiti",
        "subtitlu": "Portalul întunecat",
        "descriere": "Bine ai venit în tărâmul umbrelor.",
        "despre_titlu": "Cine suntem",
        "despre_text": "Scrie aici textul.",
        "contact_text": "Email: recuperable@proton.me\nInstagram: @ilostmymindinhysteria\nDiscord: moneyspreader47",
        "tema": "Satanică",
        "culoare1": "#8B0000",
        "culoare2": "#c41e3a",
        "fundal": "#0a0a0a",
        "comentarii": []
    }
    for i in range(1, 21):
        d[f"url{i}"] = ""
    for i in range(1, 7):
        d[f"video{i}"] = ""
    return d

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

data = load_data()

# asigură-te că există lista de comentarii
if "comentarii" not in data:
    data["comentarii"] = []

teme = {
    "Satanică": {"c1": "#8B0000", "c2": "#c41e3a", "bg": "#0a0a0a"},
    "RGB Neon": {"c1": "#ff00ff", "c2": "#00ffff", "bg": "#0a0a12"},
    "Cyberpunk": {"c1": "#00f0ff", "c2": "#ff00aa", "bg": "#0a0a15"},
    "Blood Red": {"c1": "#ff0000", "c2": "#8B0000", "bg": "#120000"},
    "Neon Purple": {"c1": "#bf00ff", "c2": "#7b00ff", "bg": "#0d001a"},
    "Toxic Green": {"c1": "#39ff14", "c2": "#00ff9f", "bg": "#001a0d"},
    "Gold Black": {"c1": "#ffd700", "c2": "#b8860b", "bg": "#0f0f0a"},
    "Ice Blue": {"c1": "#00d4ff", "c2": "#0077ff", "bg": "#000a12"},
}

if data.get("tema") in teme:
    data["culoare1"] = teme[data["tema"]]["c1"]
    data["culoare2"] = teme[data["tema"]]["c2"]
    data["fundal"] = teme[data["tema"]]["bg"]

c1 = data.get("culoare1", "#8B0000")
c2 = data.get("culoare2", "#c41e3a")
bg = data.get("fundal", "#0a0a0a")

st.markdown(f"""
<style>
    .stApp {{ background: radial-gradient(ellipse at center, {bg} 0%, #000 80%); color: #e0e0e0; }}
    .stApp::before {{
        content: "⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧ ⛧";
        position: fixed; top: 0; left: 0; width: 200%; height: 200%;
        font-size: 3rem; color: {c1}22; animation: floatPentagrams 40s linear infinite;
        pointer-events: none; z-index: 0; letter-spacing: 40px; line-height: 80px;
        white-space: pre-wrap; word-break: break-all;
    }}
    @keyframes floatPentagrams {{ 0% {{ transform: translateY(0) rotate(0deg); }} 100% {{ transform: translateY(-50%) rotate(10deg); }} }}
    h1, h2, h3 {{ color: {c2} !important; text-shadow: 0 0 10px {c1}, 0 0 20px {c1}; animation: pulseGlow 3s ease-in-out infinite; }}
    @keyframes pulseGlow {{ 0%, 100% {{ text-shadow: 0 0 10px {c1}, 0 0 20px {c1}; }} 50% {{ text-shadow: 0 0 20px {c2}, 0 0 40px {c2}; }} }}
    [data-testid="stSidebar"] {{ background: linear-gradient(180deg, #111 0%, {bg} 100%); border-right: 2px solid {c1}; }}
    .stButton > button {{ background: linear-gradient(90deg, {c1}, {c2}) !important; color: white !important; border: 1px solid {c2} !important; border-radius: 8px !important; width: 100%; }}
    .stTextInput input, .stTextArea textarea {{ background-color: #1a1a1a !important; color: #e0e0e0 !important; border: 1px solid {c1} !important; }}
    img {{ border-radius: 8px; border: 2px solid {c1}; box-shadow: 0 0 12px {c1}88; }}
    [data-testid="stMetric"] {{ background: rgba(20,0,0,0.6); border: 1px solid {c1}; border-radius: 10px; padding: 10px; }}
    hr {{ border: none; height: 1px; background: linear-gradient(90deg, transparent, {c1}, transparent); }}
    .dev-credit {{ position: fixed; bottom: 12px; right: 18px; font-size: 13px; font-family: 'Courier New', monospace; color: {c2}; z-index: 9999; pointer-events: none; text-shadow: 0 0 5px {c1}; animation: glitch 2.5s infinite; opacity: 0.85; }}
    .dev-credit::before, .dev-credit::after {{ content: "developer - eric"; position: absolute; top: 0; left: 0; width: 100%; height: 100%; }}
    .dev-credit::before {{ color: #ff003c; z-index: -1; animation: glitch-top 1.8s infinite linear alternate-reverse; }}
    .dev-credit::after {{ color: #00ffff; z-index: -2; animation: glitch-bottom 2.2s infinite linear alternate-reverse; }}
    @keyframes glitch {{ 0%, 90%, 100% {{ transform: none; }} 92% {{ transform: skew(-1deg); }} 94% {{ transform: skew(1.5deg); }} }}
    @keyframes glitch-top {{ 0%, 100% {{ clip-path: inset(0 0 60% 0); transform: translate(0); }} 40% {{ clip-path: inset(0 0 70% 0); transform: translate(3px, 1px); }} }}
    @keyframes glitch-bottom {{ 0%, 100% {{ clip-path: inset(50% 0 0 0); transform: translate(0); }} 50% {{ clip-path: inset(40% 0 0 0); transform: translate(-3px, -1px); }} }}
    .comment-box {{
        background: rgba(30,0,0,0.5);
        border-left: 3px solid {c1};
        padding: 12px 16px;
        margin-bottom: 12px;
        border-radius: 0 8px 8px 0;
    }}
    .comment-name {{ color: {c2}; font-weight: bold; font-size: 1.05rem; }}
    .comment-time {{ color: #888; font-size: 0.8rem; margin-left: 8px; }}
    .comment-text {{ margin-top: 6px; color: #ddd; }}
</style>
""", unsafe_allow_html=True)

if "admin" not in st.session_state:
    st.session_state.admin = False

st.sidebar.markdown("## ⛧ blkn.lachiti")
st.sidebar.markdown("---")
pagina = st.sidebar.radio("Navigare", ["🏠 Acasă", "🖼️ Galerie", "📜 Despre", "📞 Contact", "🎨 Teme"], label_visibility="collapsed")
st.sidebar.markdown("---")

with st.sidebar.expander("🔒 Admin", expanded=False):
    parola = st.text_input("Parolă", type="password", key="pwd")
    if st.button("Intră"):
        if parola == "lachita2026":
            st.session_state.admin = True
            st.success("Acces acordat!")
            st.rerun()
        else:
            st.error("Parolă greșită")
    if st.session_state.admin:
        st.success("Ești logat ca Admin")
        if st.button("Ieși din Admin"):
            st.session_state.admin = False
            st.rerun()

st.sidebar.caption("© 2026 blkn.lachiti")

# ====================== TEME ======================
if pagina == "🎨 Teme":
    if not st.session_state.admin:
        st.warning("Doar adminul poate schimba tema.")
        st.stop()
    st.title("🎨 Teme & Culori")
    data["tema"] = st.selectbox("Temă", list(teme.keys()) + ["Personalizat"])
    if data["tema"] == "Personalizat":
        col1, col2, col3 = st.columns(3)
        data["culoare1"] = col1.color_picker("Culoare 1", data.get("culoare1", "#8B0000"))
        data["culoare2"] = col2.color_picker("Culoare 2", data.get("culoare2", "#c41e3a"))
        data["fundal"] = col3.color_picker("Fundal", data.get("fundal", "#0a0a0a"))
    if st.button("💾 Salvează Tema"):
        save_data(data)
        st.success("Tema salvată!")
        st.rerun()

# ====================== ACASĂ ======================
elif pagina == "🏠 Acasă":
    if st.session_state.admin:
        st.title("⛧ Setări Acasă")
        data["titlu"] = st.text_input("Titlu", data["titlu"])
        data["subtitlu"] = st.text_input("Subtitlu", data["subtitlu"])
        data["descriere"] = st.text_area("Descriere", data["descriere"], height=100)
        if st.button("💾 Salvează"):
            save_data(data)
            st.success("Salvat!")
            st.rerun()
        st.markdown("---")
    st.title(f"⛧ {data['titlu']}")
    st.subheader(data["subtitlu"])
    st.write(data["descriere"])
    st.markdown("---")
    st.subheader("🎵 Melodie")
    st.markdown("""
    <iframe width="100%" height="166" scrolling="no" frameborder="no" allow="autoplay"
        src="https://w.soundcloud.com/player/?url=https%3A//soundcloud.com/melihexe/blknk-disstrack&color=%238B0000&auto_play=true&hide_related=false&show_comments=true&show_user=true&show_reposts=false&show_teaser=true">
    </iframe>
    """, unsafe_allow_html=True)
    st.markdown("---")
    c1, c2, c3 = st.columns(3)
    c1.metric("Poze", "20")
    c2.metric("Video", "6")
    c3.metric("Temă", data.get("tema", "Satanică"))

# ====================== GALERIE ======================
elif pagina == "🖼️ Galerie":
    st.title("🖼️ Galerie")
    if st.session_state.admin:
        st.caption("🔐 Mod Admin – lipește linkurile")
        st.markdown("##### 20 Poze")
        cols = st.columns(2)
        for i in range(1, 21):
            with cols[(i-1) % 2]:
                data[f"url{i}"] = st.text_input(f"Poză {i}", data.get(f"url{i}", ""), key=f"u{i}")
        st.markdown("##### 6 Videoclipuri")
        for i in range(1, 7):
            data[f"video{i}"] = st.text_input(f"Video {i}", data.get(f"video{i}", ""), key=f"v{i}")
        if st.button("💾 Salvează tot"):
            save_data(data)
            st.success("Salvat!")
            st.rerun()
        st.markdown("---")

    st.subheader("📸 Poze")
    for row in range(0, 20, 4):
        cols = st.columns(4)
        for j in range(4):
            idx = row + j + 1
            with cols[j]:
                st.markdown(f"**ella lachita {idx}**")
                if data.get(f"url{idx}"):
                    st.image(data[f"url{idx}"], use_container_width=True)

    st.markdown("---")
    st.subheader("🎬 Videoclipuri")
    for row in range(0, 6, 2):
        cols = st.columns(2)
        for j in range(2):
            idx = row + j + 1
            with cols[j]:
                if data.get(f"video{idx}"):
                    st.video(data[f"video{idx}"])
                else:
                    st.info(f"Video {idx}")

# ====================== DESPRE ======================
elif pagina == "📜 Despre":
    st.title("📜 Despre")
    if st.session_state.admin:
        data["despre_titlu"] = st.text_input("Titlu", data["despre_titlu"])
        data["despre_text"] = st.text_area("Text", data["despre_text"], height=200)
        if st.button("💾 Salvează"):
            save_data(data)
            st.success("Salvat!")
            st.rerun()
        st.markdown("---")
    st.header(data["despre_titlu"])
    st.write(data["despre_text"])

# ====================== CONTACT + COMENTARII ======================
elif pagina == "📞 Contact":
    st.title("📞 Contact")
    
    if st.session_state.admin:
        data["contact_text"] = st.text_area("Informații contact", data["contact_text"], height=120)
        if st.button("💾 Salvează Contact"):
            save_data(data)
            st.success("Salvat!")
            st.rerun()
        st.markdown("---")
    
    st.write(data["contact_text"])
    
    st.markdown("### Lasă un comentariu")
    with st.form("form_comentariu", clear_on_submit=True):
        nume = st.text_input("Numele tău")
        mesaj = st.text_area("Mesajul tău")
        trimite = st.form_submit_button("Trimite ⛧")
        
        if trimite:
            if nume.strip() and mesaj.strip():
                acum = datetime.now().strftime("%d.%m.%Y  •  %H:%M")
                data["comentarii"].insert(0, {
                    "nume": nume.strip(),
                    "mesaj": mesaj.strip(),
                    "timp": acum
                })
                save_data(data)
                st.success("Comentariul a fost postat!")
                st.rerun()
            else:
                st.warning("Completează numele și mesajul.")
    
    st.markdown("---")
    st.subheader(f"💬 Comentarii ({len(data['comentarii'])})")
    
    if not data["comentarii"]:
        st.info("Încă nu există comentarii. Fii primul!")
    else:
        for com in data["comentarii"]:
            st.markdown(f"""
            <div class="comment-box">
                <span class="comment-name">⛧ {com['nume']}</span>
                <span class="comment-time">{com['timp']}</span>
                <div class="comment-text">{com['mesaj']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        # Admin poate șterge toate comentariile
        if st.session_state.admin:
            if st.button("🗑️ Șterge toate comentariile"):
                data["comentarii"] = []
                save_data(data)
                st.success("Toate comentariile au fost șterse.")
                st.rerun()

# ====================== FOOTER ======================
st.markdown("---")
st.caption("⛧ blkn.lachiti — 2026")
st.markdown('<div class="dev-credit">developer - eric</div>', unsafe_allow_html=True)
