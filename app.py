# Pastel Drift - Interactive Generative Poster (Streamlit web app)
# Arts and Advanced Big Data | From Colab to the Web

import io
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

# Four pastel palettes for the poster
PALETTES = {
    "Lilac": ["#C9A7E8", "#E8B4D8", "#A9C8F0", "#F3C9DD", "#B8E0D2"],
    "Mint":  ["#A8E6CF", "#9AD7E0", "#DCEDC1", "#B5D8F7", "#C3F0CA"],
    "Dawn":  ["#F6C6A8", "#F9E0A3", "#F2A7B8", "#E9C8F2", "#BFD7EA"],
    "Fog":   ["#C8CCD8", "#D9C9D6", "#BFD3D0", "#E3DCCB", "#B9C4E2"],
}
BG = "#FAFAF7"      # off-white paper
MAX_LAYERS = 20


@st.cache_data
def plan_shapes(seed):
    # Decide every shape once per seed: position, size, alpha and edge noise.
    # The sliders only change how many are shown and how strongly they wobble,
    # so shapes never jump when a slider moves.
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * np.pi, 300)
    shapes = []
    for _ in range(MAX_LAYERS):
        noise = sum(rng.uniform(0, 1) / f * np.sin(f * t + rng.uniform(0, 2 * np.pi))
                    for f in range(2, 6))            # smooth low-frequency waves
        shapes.append(dict(cx=rng.uniform(0, 1), cy=rng.uniform(0, 1.2),
                           r=rng.uniform(0.16, 0.34), alpha=rng.uniform(0.45, 0.7),
                           noise=noise / np.abs(noise).max()))
    return t, shapes


def draw_poster(seed, layers, wobble, palette, title):
    t, shapes = plan_shapes(seed)
    colors = PALETTES[palette]
    fig = plt.figure(figsize=(5, 7))
    fig.patch.set_facecolor(BG)
    ax = fig.add_axes([0, 0, 1, 0.86])              # top 14% is kept for the title
    ax.set(xlim=(0, 1), ylim=(0, 1.204), facecolor=BG)
    ax.set_xticks([]); ax.set_yticks([])
    for side in ax.spines.values():
        side.set_visible(False)
    for i, s in enumerate(shapes[:layers]):
        rad = s["r"] * (1 + wobble * s["noise"])
        ax.fill(s["cx"] + rad * np.cos(t), s["cy"] + rad * np.sin(t),
                facecolor=colors[i % len(colors)], alpha=s["alpha"],
                edgecolor=(0.3, 0.3, 0.3, 0.25), linewidth=0.7)
    fig.text(0.07, 0.955, title, fontsize=22, weight="bold", color="#2E2A33", va="top")
    fig.text(0.07, 0.905, f"{palette}  |  seed {seed}  |  {layers} layers  |  wobble {wobble:.2f}",
             fontsize=9, color="#2E2A33", va="top")
    return fig


# ---------------- Web page ----------------
st.set_page_config(page_title="Pastel Drift", page_icon="🎨", layout="centered")
st.title("Pastel Drift")
st.caption("Interactive Generative Poster · Arts and Advanced Big Data · From Colab to the Web")

st.sidebar.header("Controls")
title = st.sidebar.text_input("Poster title", "PASTEL DRIFT")
palette = st.sidebar.selectbox("Palette", list(PALETTES))
layers = st.sidebar.slider("Layers", 3, MAX_LAYERS, 8)
wobble = st.sidebar.slider("Wobble", 0.0, 0.6, 0.25, 0.05)
seed = st.sidebar.number_input("Seed", 0, 9999, 5, 1)
if st.sidebar.button("🎲 Random seed"):
    seed = int(np.random.randint(0, 10000))

fig = draw_poster(int(seed), layers, wobble, palette, title)
st.pyplot(fig)

# Download the current poster as a PNG
buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=200, facecolor=BG)
st.download_button("Download PNG", buf.getvalue(),
                   file_name=f"pastel_drift_seed{seed}.png", mime="image/png")

st.markdown(
    "**How it works** — each seed decides the position, size, transparency and edge "
    "noise of up to 20 shapes. *Layers* shows more or fewer of them, and *Wobble* "
    "scales how far their edges ripple. The edges are made from a few smooth sine "
    "waves, so they curve gently instead of looking jagged."
)
