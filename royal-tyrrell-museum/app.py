"""There's No Place Like Alberta — Royal Tyrrell Museum visit, 19 Dec 2026.
Book (45 chapters), model gallery, simulations and mammoth animation.
Reconstructions are artistic interpretations, not museum specimens.
"""
import base64
import importlib
import io
import textwrap

import streamlit as st
from PIL import Image, ImageDraw, ImageFont

from data.chapters import CHAPTERS, IMAGE_MODULES

st.set_page_config(
    page_title="There's No Place Like Alberta — Royal Tyrrell Museum",
    page_icon="🦖",
    layout="wide",
)

# Force readable dark-on-light in both themes.
st.markdown(
    """
    <style>
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #faf6ee !important; color: #231e19 !important;
    }
    .stApp p, .stApp li, .stApp span, .stApp label,
    .stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: #231e19 !important; }
    [data-testid="stSidebar"] { background-color: #f1e9da !important; }
    [data-testid="stSidebar"] * { color: #231e19 !important; }
    .stTabs [data-baseweb="tab"] { color: #231e19 !important; font-size: 1.05rem; }
    .chapter-body { font-size: 1.15rem; line-height: 1.65; }
    .note { background: #fff; border-left: 5px solid #96402c; padding: 0.8rem 1rem;
            border-radius: 6px; margin: 0.8rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data(show_spinner=False)
def load_images():
    images = {}
    for i in range(IMAGE_MODULES):
        mod = importlib.import_module(f"data.images_{i}")
        images.update(mod.IMAGES)
    return {k: base64.b64decode(v) for k, v in images.items()}


@st.cache_data(show_spinner=False)
def load_video():
    parts = []
    for i in range(3):
        mod = importlib.import_module(f"data.video_{i}")
        parts.append(mod.PART)
    return base64.b64decode("".join(parts))


IMAGES = load_images()


@st.cache_data(show_spinner="Building your book PDF…")
def build_pdf():
    W, H, BG, INK, ACC = 900, 1273, (250, 246, 238), (35, 30, 25), (150, 60, 40)

    def font(sz, bold=False):
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
        try:
            return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", sz)
        except OSError:
            return ImageFont.load_default()

    def wrap(draw, text, f, x, y, maxw, lh):
        for para in text.split("\n"):
            if not para:
                y += lh // 2
                continue
            line = ""
            for word in para.split():
                trial = (line + " " + word).strip()
                if draw.textlength(trial, font=f) > maxw:
                    draw.text((x, y), line, font=f, fill=INK)
                    y += lh
                    line = word
                else:
                    line = trial
            if line:
                draw.text((x, y), line, font=f, fill=INK)
                y += lh
        return y

    pages = []
    cover = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(cover)
    pic = Image.open(io.BytesIO(IMAGES["ch08"])).convert("RGB")
    pic.thumbnail((800, 650))
    cover.paste(pic, ((W - pic.width) // 2, 50))
    y = 50 + pic.height + 30
    d.text((60, y), "THERE'S NO PLACE", font=font(54, True), fill=ACC)
    d.text((60, y + 65), "LIKE ALBERTA", font=font(54, True), fill=ACC)
    wrap(d, "A family visit to the Royal Tyrrell Museum, Drumheller\n19 December 2026\n\n"
            "Fossils completed, creatures brought back to life,\nand the stories behind them.",
         font(26), 60, y + 165, 800, 38)
    pages.append(cover)

    for ch in CHAPTERS:
        page = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(page)
        title = ch["title"]
        f_title = font(32, True)
        while d.textlength(title, font=f_title) > 800 and f_title.size > 18:
            f_title = font(f_title.size - 2, True)
        d.text((50, 40), title, font=f_title, fill=ACC)
        pic = Image.open(io.BytesIO(IMAGES[ch["key"]])).convert("RGB")
        pic.thumbnail((800, 760))
        page.paste(pic, ((W - pic.width) // 2, 110))
        wrap(d, ch["body"], font(24), 50, 110 + pic.height + 25, 800, 34)
        d.text((50, H - 55), "There's No Place Like Alberta", font=font(18), fill=(120, 110, 100))
        pages.append(page)

    end = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(end)
    wrap(d, "THE END\n\nDrumheller shows the finished skeletons.\n"
            "Dinosaur Provincial Park shows the ground\nthey came out of.\n\n"
            "Next chapter: a camping weekend among\nthe hoodoos, May to September,\n"
            "when the guided fossil tours run.", font(32, True), 70, 220, 780, 52)
    pages.append(end)

    buf = io.BytesIO()
    pages[0].save(buf, "PDF", save_all=True, append_images=pages[1:], resolution=110)
    return buf.getvalue()


st.title("🦖 There's No Place Like Alberta")
st.subheader("A family visit to the Royal Tyrrell Museum, Drumheller — 19 December 2026")
st.markdown(
    '<div class="note">Fossils completed, creatures brought back to life, and the stories '
    "behind them — 45 chapters, from the first sea floors 510 million years ago to the "
    "Ice Age mammoth takedown. <b>Reconstructions are artistic interpretations</b>, "
    "not museum specimens; colours are artistic licence where fossils do not preserve them.</div>",
    unsafe_allow_html=True,
)

tab_book, tab_gallery, tab_sims, tab_about = st.tabs(
    ["📖 The Book", "🖼️ Model Gallery", "🎮 Simulations & Animation", "ℹ️ About the Visit"]
)

with tab_book:
    titles = [c["title"] for c in CHAPTERS]
    choice = st.selectbox("Choose a chapter", titles, index=0)
    idx = titles.index(choice)
    col_prev, col_num, col_next = st.columns([1, 2, 1])
    with col_num:
        st.markdown(f"**Chapter {idx + 1} of {len(CHAPTERS)}**")
    ch = CHAPTERS[idx]
    st.header(ch["title"])
    st.image(IMAGES[ch["key"]], width="stretch")
    st.markdown(f'<p class="chapter-body">{ch["body"]}</p>', unsafe_allow_html=True)
    st.divider()
    st.download_button(
        "⬇️ Download the full book (PDF, 47 pages)",
        data=build_pdf(),
        file_name="Theres_No_Place_Like_Alberta_Museum_Book_2026-12-19.pdf",
        mime="application/pdf",
    )
    st.caption("The PDF is generated from the chapters and images on this page.")

with tab_gallery:
    st.header("All 45 models & exhibits")
    query = st.text_input("Search chapters", placeholder="e.g. mosasaur, mammoth, ceratopsian…")
    shown = [c for c in CHAPTERS
             if not query or query.lower() in (c["title"] + " " + c["body"]).lower()]
    st.caption(f"Showing {len(shown)} of {len(CHAPTERS)} chapters")
    cols = st.columns(3)
    for i, c in enumerate(shown):
        with cols[i % 3]:
            st.image(IMAGES[c["key"]], width="stretch")
            st.markdown(f"**{c['title']}**")
            st.write(textwrap.shorten(c["body"], width=180, placeholder="…"))

with tab_sims:
    st.header("Interactive simulations")
    st.markdown(
        """
        Two 3D simulations were built from this visit's fossil photos. They open from
        the Muse chat where they were created:

        - **🌊 Mosasaurus Simulation** — *Mosasaurus missouriensis* swimming the Bearpaw Sea.
          Peel between Skeleton / Muscle / Skin (plus X-ray), Hunt, Surface to breathe,
          Glide, steering, anatomy labels and human scale.
        - **🐺 Dire Wolf Simulation** — a five-wolf pack on a snowy Ice Age steppe.
          Skeleton / Muscle / Skin & fur layers, pack howl, hunt the bison, camera views
          and human scale.
        """
    )
    st.divider()
    st.header("🎬 Mammoth Takedown — animation")
    st.video(load_video())
    st.caption(
        "12-second animation: the mammoth trumpets under a full moon, knocks back a "
        "leaping sabre-toothed cat with a tusk swing, and stands dominant as both cats "
        "retreat. Compressed for the web; original delivered in chat."
    )

with tab_about:
    st.header("About the visit")
    st.markdown(
        """
        - **Where:** Royal Tyrrell Museum, Drumheller, Alberta — one of the world's
          great dinosaur museums, in the Red Deer River badlands.
        - **When:** Saturday, 19 December 2026.
        - **What happened:** exhibit by exhibit, fossils were completed into skeletons,
          given skin and muscle, turned into 3D-style models, a comic, two interactive
          simulations and an animation — then gathered into this 45-chapter book.
        - **The arc:** first sea floors (~470 million years) → backbones → Dunkleosteus →
          Ichthyostega → amphibians and reptiles → Dimetrodon → Shonisaurus → Jurassic
          giants → Alberta's Cretaceous dinosaurs → the Bearpaw Sea → mammals →
          woolly rhino, dire wolf and mammoth.
        - **Next chapter:** Dinosaur Provincial Park near Brooks — Drumheller shows the
          finished skeletons; the park shows the ground they came out of. Guided fossil
          tours run roughly May–October.
        """
    )
    st.info("In Alberta, fossils belong to everyone — protected under the Historical "
            "Resources Act, even when found on private land.")

st.divider()
st.caption("There's No Place Like Alberta · Royal Tyrrell Museum, Drumheller · 19 December 2026 · "
           "Reconstructions are artistic interpretations.")
