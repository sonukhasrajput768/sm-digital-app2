import streamlit as st
import google.generativeai as genai
from PIL import Image, ImageEnhance, ImageOps, ImageFilter
import io

# --- 1. इंजन की सेटिंग (Sonu's Engine) ---
# यहाँ चिंटू का असली दिमाग लगा है
API_KEY = "AIzaSyCxoR5hpSsvV8_9ivZCZmvHEOf_BPYmY3Y" 
genai.configure(api_key=API_KEY)

st.set_page_config(page_title="SM Photo Digital WORLD", layout="wide")

# डेटा सुरक्षित रखने की तिजोरी (No Delete Policy)
if "active_page" not in st.session_state: st.session_state.active_page = "Home"
if "wallet" not in st.session_state: st.session_state.wallet = 3000
if "chat_history" not in st.session_state: st.session_state.chat_history = []

# --- 2. प्रीमियम लुक (Sonu Rajput Special CSS) ---
st.markdown("""
    <style>
    .stApp { background: #050505; color: white; }
    div.stButton > button {
        background: rgba(0, 255, 163, 0.1); color: #00FFA3; 
        border-radius: 15px; height: 90px; width: 100%; font-weight: bold;
        border: 1px solid #00FFA3; transition: 0.3s;
    }
    div.stButton > button:hover {
        background: #00FFA3; color: black; box-shadow: 0px 0px 30px #00FFA3;
    }
    .chat-bubble { background: #111; padding: 15px; border-radius: 10px; border-left: 5px solid #00FFA3; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

# --- 3. साइडबार ---
with st.sidebar:
    st.title("🚩 SM DIGITAL")
    st.write(f"👤 सोनू राजपूत ✔️")
    st.write(f"💰 वॉलेट: ₹{st.session_state.wallet}")
    st.write("📍 श्रीगंगानगर, राजस्थान")
    st.write("---")
    if st.button("🏠 वापस होम (Home)"):
        st.session_state.active_page = "Home"
        st.rerun()

# --- 4. पेज नेविगेशन (The Engine) ---

# --- HOME PAGE ---
if st.session_state.active_page == "Home":
    st.title("🚀 SM मास्टर डैशबोर्ड")
    st.write("### ")
    
    r1 = st.columns(4)
    with r1[0]:
        if st.button("🤖\nChintu AI"):
            st.session_state.active_page = "Chintu_AI"; st.rerun()
    with r1[1]:
        if st.button("🌌\nSky Changer"):
            st.session_state.active_page = "Sky_Changer"; st.rerun()
    with r1[2]:
        if st.button("✏️\nMagic Eraser"):
            st.session_state.active_page = "Magic_Eraser"; st.rerun()
    with r1[3]:
        if st.button("⏳\nTime Machine"):
            st.session_state.active_page = "Future_Face"; st.rerun()

    r2 = st.columns(4)
    with r2[0]: st.button("✨\nFace Glow")
    with r2[1]: st.button("🎞️\nReels Maker")
    with r2[2]: st.button("🎨\nPainting")
    with r2[3]: 
        if st.button("👤\nMy Account"):
            st.session_state.active_page = "Me"; st.rerun()

# --- CHINTU AI PAGE (FIXED) ---
elif st.session_state.active_page == "Chintu_AI":
    st.header("🤖 चिंटू AI - आपका पर्सनल दोस्त")
    u_msg = st.text_input("सोनू भाई, क्या पूछना है?")
    
    if st.button("Ask Chintu 🚀"):
        if u_msg:
            with st.spinner("चिंटू सोच रहा है..."):
                try:
                    # अपडेटेड मॉडल नाम जो 404 नहीं देगा
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    res = model.generate_content(f"तुम सोनू राजपूत के पर्सनल AI हो। जवाब हिंदी में दो। सवाल: {u_msg}")
                    st.session_state.chat_history.append(("सोनू भाई", u_msg))
                    st.session_state.chat_history.append(("चिंटू", res.text))
                except:
                    st.error("सोनू भाई, चिंटू को इंटरनेट की ज़रूरत है!")
    
    for role, text in st.session_state.chat_history[::-1]:
        st.markdown(f"<div class='chat-bubble'><b>{role}:</b> {text}</div>", unsafe_allow_html=True)

# --- SKY CHANGER PAGE ---
elif st.session_state.active_page == "Sky_Changer":
    st.header("🌌 AI Sky Changer")
    up = st.file_uploader("आसमान बदलने के लिए फोटो चुनें", type=["jpg", "png", "jpeg"])
    if up:
        img = Image.open(up)
        st.image(img, caption="Original Photo", width=400)
        if st.button("जादू शुरू करें 🔥"):
            res = ImageEnhance.Color(img).enhance(1.8)
            st.image(res, caption="जादू हो गया!")
            st.session_state.wallet += 350
            st.success("₹350 वॉलेट में जमा हुए!")

# --- PROFILE PAGE ---
elif st.session_state.active_page == "Me":
    st.header("👤 सोनू राजपूत का प्रोफाइल")
    st.markdown(f"""
        <div style='background: #111; padding: 30px; border-radius: 20px; border: 2px solid #00FFA3; text-align:center;'>
            <h1>Sonu Rajput ✔️</h1>
            <h3>कुल कमाई: ₹{st.session_state.wallet}</h3>
            <p>Master Developer | Sri Ganganagar</p>
        </div>
    """, unsafe_allow_html=True)

st.write("---")
st.caption("SM Photo Digital | Mobile Ready Version 🚀")
