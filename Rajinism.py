import streamlit as st
import streamlit.components.v1 as components
import base64
import os

st.set_page_config(page_title="Rajinism - Motion Poster", layout="wide")

# Replace with your exact image path
IMAGE_PATH = r"C:\GEN_AI\Week_1_assignment\KALA.jpg"

def set_background(image_path):
    if not os.path.exists(image_path):
        st.warning(f"Background image not found at `{image_path}` — showing dark cinema backdrop.")
        st.markdown(
            "<style>.stApp { background: radial-gradient(circle at center, #1a0505 0%, #000000 100%); }</style>",
            unsafe_allow_html=True
        )
        return

    ext = os.path.splitext(image_path)[1].lstrip(".").lower()
    if ext == "jpg":
        ext = "jpeg"

    with open(image_path, "rb") as img_file:
        encoded = base64.b64encode(img_file.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            /* Subtle dark tint on the top-left for title contrast while keeping Rajini's face bright */
            background-image: linear-gradient(
                                135deg,
                                rgba(0, 0, 0, 0.65) 0%,
                                rgba(0, 0, 0, 0.15) 45%,
                                rgba(0, 0, 0, 0.35) 100%
                              ), 
                              url("data:image/{ext};base64,{encoded}");
            background-size: cover;
            background-position: center top;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        /* Hide default Streamlit header and remove container padding so card hugs top-left */
        header[data-testid="stHeader"] {{ background: transparent; }}
        .block-container {{
            padding-top: 1.2rem;
            padding-left: 1.5rem;
            padding-right: 1.5rem;
            padding-bottom: 0rem;
            max-width: 100%;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_background(IMAGE_PATH)

# Top-Left Interactive Motion Poster Title Block
motion_poster_html = """
<!DOCTYPE html>
<html>
<head>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@900&family=Montserrat:wght@600;800&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: transparent;
    display: flex;
    justify-content: flex-start;
    align-items: flex-start;
    padding: 8px;
    height: 270px;
    overflow: hidden;
    font-family: 'Montserrat', sans-serif;
    perspective: 1000px;
  }

  .poster-stage {
    position: relative;
    width: 100%;
    max-width: 560px;
    height: 235px;
    padding: 24px 30px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: flex-start;
    border-radius: 16px;
    background: radial-gradient(circle at var(--mx, 30%) var(--my, 40%), rgba(255, 60, 0, 0.30), rgba(0, 0, 0, 0.65) 75%);
    backdrop-filter: blur(5px);
    border: 1px solid rgba(255, 215, 0, 0.42);
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.85), inset 0 0 25px rgba(255, 50, 0, 0.25);
    transform-style: preserve-3d;
    transition: transform 0.12s ease-out;
    cursor: pointer;
    overflow: hidden;
  }

  .superstar-tag {
    font-size: 11px;
    letter-spacing: 6px;
    color: #FFD700;
    text-transform: uppercase;
    margin-bottom: 6px;
    opacity: 0;
    animation: fadeSlideDown 0.9s ease-out 0.3s forwards;
    text-shadow: 0 0 10px rgba(255, 215, 0, 0.8);
    transform: translateZ(30px);
  }

  .title-wrap {
    position: relative;
    transform: translateZ(60px);
  }

  .motion-title {
    font-family: 'Cinzel', serif;
    font-size: clamp(42px, 5.5vw, 66px);
    font-weight: 900;
    letter-spacing: 5px;
    line-height: 1.05;
    text-transform: uppercase;
    background: linear-gradient(110deg, #ff1e1e 15%, #ffd700 45%, #ffffff 50%, #ffd700 55%, #b30000 85%);
    background-size: 220% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 16px rgba(255, 30, 30, 0.75));
    animation: slamIn 0.85s cubic-bezier(0.16, 1, 0.3, 1) forwards,
               shineSweep 3.5s linear infinite,
               pulseGlow 2.4s ease-in-out infinite alternate;
  }

  .divider-line {
    width: 0;
    height: 3px;
    margin-top: 10px;
    background: linear-gradient(90deg, #FFD700, #FF2E2E, transparent);
    animation: expandLine 1.1s ease-out 0.5s forwards;
  }

  .subtitle {
    margin-top: 10px;
    font-size: 14px;
    font-weight: 600;
    color: #f5f5f5;
    letter-spacing: 1px;
    text-align: left;
    line-height: 1.4;
    opacity: 0;
    transform: translateZ(35px);
    animation: fadeSlideUp 1s ease-out 0.7s forwards;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.95);
  }

  .ember {
    position: absolute;
    bottom: -10px;
    width: 4px;
    height: 4px;
    background: #ffae00;
    border-radius: 50%;
    box-shadow: 0 0 8px #ff4500;
    animation: rise linear infinite;
    opacity: 0;
  }

  @keyframes slamIn {
    0% { transform: scale(2.1); opacity: 0; filter: blur(10px); }
    100% { transform: scale(1); opacity: 1; filter: drop-shadow(0 6px 16px rgba(255, 30, 30, 0.75)); }
  }

  @keyframes shineSweep {
    0% { background-position: 200% center; }
    100% { background-position: -200% center; }
  }

  @keyframes pulseGlow {
    from { filter: drop-shadow(0 0 10px rgba(255, 46, 46, 0.6)); }
    to { filter: drop-shadow(0 0 22px rgba(255, 215, 0, 0.95)); }
  }

  @keyframes fadeSlideDown {
    from { opacity: 0; transform: translateY(-14px) translateZ(30px); }
    to { opacity: 1; transform: translateY(0) translateZ(30px); }
  }

  @keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(14px) translateZ(35px); }
    to { opacity: 1; transform: translateY(0) translateZ(35px); }
  }

  @keyframes expandLine {
    to { width: 85%; }
  }

  @keyframes rise {
    0% { transform: translateY(0) scale(1); opacity: 0; }
    20% { opacity: 0.9; }
    100% { transform: translateY(-250px) scale(0.2); opacity: 0; }
  }
</style>
</head>
<body>
  <div class="poster-stage" id="stage">
    <div class="superstar-tag">★ THE ONE &amp; ONLY SUPERSTAR ★</div>
    <div class="title-wrap">
      <div class="motion-title" id="title">RAJINISM</div>
    </div>
    <div class="divider-line"></div>
    <div class="subtitle">Happy Birthday Rajini Sir! Enjoy exploring the world of Rajinism!</div>
  </div>

  <script>
    const stage = document.getElementById('stage');
    const title = document.getElementById('title');

    stage.addEventListener('mousemove', (e) => {
      const rect = stage.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;

      const rotateX = ((y - centerY) / centerY) * -10;
      const rotateY = ((x - centerX) / centerX) * 10;

      stage.style.transform = `rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
      stage.style.setProperty('--mx', `${(x / rect.width) * 100}%`);
      stage.style.setProperty('--my', `${(y / rect.height) * 100}%`);
    });

    stage.addEventListener('mouseleave', () => {
      stage.style.transform = 'rotateX(0deg) rotateY(0deg)';
      stage.style.setProperty('--mx', '30%');
      stage.style.setProperty('--my', '40%');
    });

    stage.addEventListener('click', () => {
      title.style.animation = 'none';
      title.offsetHeight;
      title.style.animation = 'slamIn 0.85s cubic-bezier(0.16, 1, 0.3, 1) forwards, shineSweep 3.5s linear infinite, pulseGlow 2.4s ease-in-out infinite alternate';
    });

    for (let i = 0; i < 18; i++) {
      const ember = document.createElement('div');
      ember.className = 'ember';
      ember.style.left = Math.random() * 100 + '%';
      ember.style.animationDuration = (2.5 + Math.random() * 3) + 's';
      ember.style.animationDelay = (Math.random() * 3) + 's';
      stage.appendChild(ember);
    }
  </script>
</body>
</html>
"""

components.html(motion_poster_html, height=280)