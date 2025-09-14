import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Birthday Wish", page_icon="🎂", layout="wide")

st.title("🎉 Birthday Surprise 🎉")
st.write("Click the button below to reveal the surprise!")

# Fireworks + Music HTML + JS
fireworks_html = """
<style>
body {
  margin: 0;
  overflow: hidden;
  background: black;
}
#fireworksCanvas {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  z-index: 9999;
}
</style>

<canvas id="fireworksCanvas"></canvas>
<audio id="bdaySong" autoplay>
  <source src="https://www2.cs.uic.edu/~i101/SoundFiles/HappyBirthdaySong.mp3" type="audio/mpeg">
</audio>

<script>
const canvas = document.getElementById('fireworksCanvas');
const ctx = canvas.getContext('2d');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

let particles = [];

function random(min, max) {
  return Math.random() * (max - min) + min;
}

function createFirework(x, y) {
  const count = 100;
  for (let i = 0; i < count; i++) {
    const angle = (i / count) * (Math.PI * 2);
    const speed = random(2, 7);
    particles.push({
      x: x,
      y: y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      alpha: 1,
      color: `hsl(${Math.random() * 360}, 100%, 50%)`
    });
  }
}

function animate() {
  ctx.fillStyle = "rgba(0, 0, 0, 0.2)";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  
  particles.forEach((p, i) => {
    p.x += p.vx;
    p.y += p.vy;
    p.alpha -= 0.01;
    ctx.globalAlpha = p.alpha;
    ctx.fillStyle = p.color;
    ctx.beginPath();
    ctx.arc(p.x, p.y, 2, 0, Math.PI * 2);
    ctx.fill();
    
    if (p.alpha <= 0) {
      particles.splice(i, 1);
    }
  });
  
  requestAnimationFrame(animate);
}

// Auto fire every 1.5s
setInterval(() => {
  createFirework(random(0, canvas.width), random(0, canvas.height / 2));
}, 1500);

animate();
</script>
"""

# Button
if st.button("Click Me 🎁"):
    st.markdown(
        "<h1 style='text-align:center; color:pink;'>🎂🥳 Happy Birthday Sakshi 🎉🎊</h1>",
        unsafe_allow_html=True,
    )
    # Show fireworks + play music
    components.html(fireworks_html, height=900, width=1500)
