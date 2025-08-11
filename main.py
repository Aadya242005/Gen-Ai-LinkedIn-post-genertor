import streamlit as st
import base64
from pathlib import Path
from few_shot import FewShotPosts
from post_generator import generate_post

st.set_page_config(page_title="GenAI LinkedIn Post Creator", layout="wide", page_icon="🔗")

# ---------- Background helper ----------
def set_bg(image_path: str):
    """Set a full-screen background (uses base64 embedding)."""
    img_path = Path(image_path)
    if not img_path.exists():
        st.warning(f"Background file not found: {image_path}. Using neutral background.")
        return
    data = base64.b64encode(img_path.read_bytes()).decode()
    mime = "jpeg"
    if image_path.lower().endswith(".png"):
        mime = "png"
    elif image_path.lower().endswith(".webp"):
        mime = "webp"
    elif image_path.lower().endswith(".avif"):
        mime = "avif"
    css = f"""
    <style>
    .stApp {{
        background-image: url("data:image/{mime};base64,{data}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    /* glass card */
    .glass {{
        background: rgba(255,255,255,0.82);
        border-radius: 16px;
        padding: 28px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.15);
        backdrop-filter: blur(6px);
        color: #103b3b; /* default readable text */
    }}
    /* headings & text */
    .title {{
        font-family: 'Segoe UI', Roboto, Arial;
        font-weight: 800;
        letter-spacing: 1px;
        color: #103b3b;
    }}
    .small-muted {{
        font-size:12px; color:#6b6b6b;
    }}
    /* styled generate button */
    .generate-btn > button {{
        background: linear-gradient(90deg,#34d399,#10b981);
        color: white;
        border-radius: 10px;
        padding: 10px 18px;
        font-weight:700;
        border: none;
    }}
    /* small footer caption */
    .footer-caption {{font-size:11px; color:#666; text-align:center; margin-top:6px;}}
    /* reduce spacing of selects */
    .stSelectbox > div, .stMultiselect > div {{padding: 4px 0 4px 0;}}
    /* generated post box */
    .generated-post {{
        background: #ecfdf5;
        color: #102a43; /* Dark blue for contrast */
        border-radius: 10px;
        padding: 14px;
        font-family: monospace;
        white-space: pre-wrap;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# ---------- copy to clipboard helper (JS) ----------
# ---------- copy to clipboard helper (JS) ----------
def copy_to_clipboard_button(text_to_copy: str, button_text="Copy Post"):
    # Escape characters so JS won't break
    safe_text = (
        text_to_copy.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\n", "\\n")
    )
    st.markdown(
        f"""
        <button id="copyBtn" 
        style="background:#0ea5a4;color:white;padding:8px 12px;
               border-radius:8px;border:none;font-weight:700">
            {button_text}
        </button>

        <script>
            const postText = "{safe_text}";
            document.getElementById("copyBtn").addEventListener("click", () => {{
                navigator.clipboard.writeText(postText);
            }});
        </script>
        """,
        unsafe_allow_html=True,
    )




# ---------- Options ----------
length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]

# ---------- Run UI ----------
def main():
    # set background using your local JPEG file
    set_bg(r"C:\Users\Dell\Desktop\GenAi\project-genai-post-generator\images.jpeg")

    st.markdown("<br><br>", unsafe_allow_html=True)
    cols = st.columns([1, 2, 1])
    with cols[1]:
        st.markdown("<div class='glass'>", unsafe_allow_html=True)
        st.markdown(
            "<div style='display:flex; align-items:center; gap:16px;'><img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' width='44'/><h1 class='title'>LinkedIn Post Generator — <span style='color:#0a66c2'>Codebasics</span></h1></div>",
            unsafe_allow_html=True)
        st.markdown("<p class='small-muted'>Generate engaging LinkedIn posts using GenAI. Choose a topic, length and language — hit generate!</p>", unsafe_allow_html=True)

        c1, c2, c3 = st.columns([1,1,1])
        fs = FewShotPosts()
        tags = fs.get_tags()

        with c1:
            selected_tag = st.selectbox("💡 Topic", options=tags)
        with c2:
            selected_length = st.selectbox("📏 Length", options=length_options)
        with c3:
            selected_language = st.selectbox("🌐 Language", options=language_options)

        st.markdown("<br>", unsafe_allow_html=True)

        generate_col1, generate_col2 = st.columns([1,3])
        with generate_col1:
            st.markdown("<div class='generate-btn'>", unsafe_allow_html=True)
            generate = st.button("🚀 Generate Post")
            st.markdown("</div>", unsafe_allow_html=True)

        with generate_col2:
            placeholder = st.empty()

        if generate:
            with st.spinner("Generating..."):
                try:
                    post = generate_post(selected_length, selected_language, selected_tag)
                except Exception as e:
                    st.error("Error generating post: " + str(e))
                    post = None

            if post:
                placeholder.markdown("---")
                st.success("✅ Your generated LinkedIn post:")
                placeholder.markdown(f"<div class='generated-post'>{post}</div>", unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)
                copy_to_clipboard_button(post, "Copy Post")
                st.markdown("<br>", unsafe_allow_html=True)
        else:
            placeholder.markdown("<div style='color:#666'>Your generated post will appear here after clicking Generate.</div>", unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)
        try:
            st.image("undraw_social-post_31m1.png", width=260)
        except Exception:
            st.markdown("<img src='https://cdn-icons-png.flaticon.com/512/732/732200.png' width='42'/>", unsafe_allow_html=True)

        st.markdown("<div class='footer-caption'>Boost your LinkedIn with GenAI 🚀 • Made with ❤️</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
