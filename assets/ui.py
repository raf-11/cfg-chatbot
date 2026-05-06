import streamlit as st
import base64

def get_base64_image(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode()

def apply_styles():
    st.markdown("""
    <style>

    html, body, [class*="css"] {
        background: radial-gradient(circle at top, #0b0f1a, #05070d);
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Header */
    .header {
        font-size: 26px;
        font-weight: 600;
    }

    .online {
        color: #00d4ff;
        font-size: 13px;
    }

    /* Animated Star */
    .star-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 30px;
    }

    .star {
        width: 230px;
        animation: float 5s ease-in-out infinite;
        filter:
          drop-shadow(0 0 25px rgba(0,200,255,0.6))
          drop-shadow(0 0 50px rgba(140,0,255,0.4));
    }

    @keyframes float {
        0% { transform: translateY(0px) scale(1); }
        50% { transform: translateY(-18px) scale(1.05); }
        100% { transform: translateY(0px) scale(1); }
    }

    /* Question text */
    .question {
        text-align: center;
        margin-top: 20px;
        font-size: 18px;
        color: #cfd9ff;
    }

    /* Chat bubble */
    .chat {
        background: linear-gradient(135deg, #1a1f3a, #111427);
        padding: 14px;
        border-radius: 14px;
        margin-top: 15px;
        border: 1px solid rgba(0,200,255,0.2);
    }

    /* Right panel */
    .panel {
        background: linear-gradient(135deg, #12162b, #0d1020);
        padding: 20px;
        border-radius: 20px;
        box-shadow:
            0 0 30px rgba(0,200,255,0.08),
            0 0 60px rgba(140,0,255,0.05);
        border: 1px solid rgba(0,200,255,0.15);
    }

    /* Primary button (cyber neon) */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #00c8ff, #8a00ff);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 12px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow:
            0 0 10px rgba(0,200,255,0.4),
            0 0 20px rgba(140,0,255,0.3);
    }

    div.stButton > button:first-child:hover {
        transform: scale(1.05);
        box-shadow:
            0 0 20px rgba(0,200,255,0.6),
            0 0 40px rgba(140,0,255,0.5);
    }

    /* Secondary cards */
    .secondary {
        background: linear-gradient(135deg, #1a1f3a, #111427);
        padding: 12px;
        border-radius: 12px;
        border: 1px solid rgba(140,0,255,0.2);
    }

    /* Divider tweak */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(to right, transparent, #00c8ff, transparent);
    }
    </style>
    """, unsafe_allow_html=True)
                
def header():
    st.markdown('<div class="header">CFG Buddy</div>', unsafe_allow_html=True)
    st.markdown('<div class="online">● Online</div>', unsafe_allow_html=True)
    st.divider()


def hero_section():
    st.markdown(
        """
        <div class="star-container">
            <img src="data:image/png;base64,{}" class="star">
        </div>
        """.format(get_base64_image("assets/star.png")),
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="question">How may I help you today?</div>',
        unsafe_allow_html=True
    )


def chat_output(sentence):
    if sentence:
        st.markdown(
            f'<div class="chat">{sentence}</div>',
            unsafe_allow_html=True
        )


def right_panel():
    st.markdown('<div class="panel">', unsafe_allow_html=True)

    st.markdown("Quick Actions")

    col1, col2 = st.columns(2)

    with col1:
        talk = st.button("Talk")

    with col2:
        search = st.button("Search")

    deriv = st.button("Show Derivation")
    tree = st.button("Show Tree")

    st.markdown('</div>', unsafe_allow_html=True)

    return talk, search, deriv, tree