import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel
from typing import List, Optional

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
     page_title="🎬 CineSchema",
     page_icon="🎬",
     layout="centered"
)


# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    max-width:1000px;
}

.hero{
    text-align:center;
    margin-bottom:2rem;
}

.hero h1{
    font-size:3.4rem;
    font-weight:700;
    margin-bottom:0.35rem;
    letter-spacing:-1px;
}

.hero p{
    color:#9ca3af;
    font-size:1.08rem;
    margin-bottom:0;
}

/* Text Area */

.stTextArea textarea{
    border-radius:18px !important;
    padding:16px !important;
    font-size:16px !important;
    border:1px solid rgba(255,255,255,.15) !important;
}

/* Button */

.stButton>button{

    width:100%;

    border-radius:999px;

    height:52px;

    font-size:17px;

    font-weight:600;

    transition:all .25s ease;

    border:none;
}

.stButton>button:hover{

    transform:translateY(-2px);

}

/* Metric Cards */

[data-testid="stMetric"]{

    background:#1f1f23;

    border:1px solid rgba(255,255,255,.08);

    padding:20px;

    border-radius:18px;

}

/* Summary */

.summary{

    background:#F6F8FA;

    color:#111827;

    padding:22px;

    border-radius:18px;

    line-height:1.8;

    font-size:16px;

}

/* Headings */

h3{

    margin-top:8px;

}

/* Footer */

.footer{

    text-align:center;

    color:#8a8a8a;

    font-size:14px;

    margin-top:30px;

}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.markdown("""
<div class="hero">

<h1>🎬 CineSchema</h1>

<p>
Extract structured movie metadata from natural language using AI.
</p>

</div>
""", unsafe_allow_html=True)

# -----------------------------
# Model
# -----------------------------
model = ChatMistralAI(
    model="mistral-medium-latest"
)

# -----------------------------
# Schema
# -----------------------------
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: Optional[str]
    rating: Optional[float]
    summary: str

parser = PydanticOutputParser(
    pydantic_object=Movie
)

# -----------------------------
# Prompt
# -----------------------------
prompt = ChatPromptTemplate.from_messages(
[
(
"system",
"""
You are an expert movie information extractor.

Extract all movie details from the paragraph.

{format_instructions}
"""
),
("human","{paragraph}")
]
)

chain = prompt | model | parser

# -----------------------------
# Input
# -----------------------------
with st.container(border=True):

    st.subheader("🎥 Movie Paragraph")

    paragraph = st.text_area(
        "",
        height=220,
        placeholder="Paste any movie description here...",
        label_visibility="collapsed"
    )

# -----------------------------
# Button
# -----------------------------
if st.button(
     "✨ Analyze Movie",
     use_container_width=True
):

    if paragraph.strip() == "":
        st.warning("Please enter a movie paragraph.")
        st.stop()

    with st.spinner("🎬 Extracting movie information..."):

        try:

            movie = chain.invoke(
                {
                    "paragraph": paragraph,
                    "format_instructions": parser.get_format_instructions()
                }
            )

            st.success("✨ Movie information extracted successfully!")

            st.markdown("<br>", unsafe_allow_html=True)

            col1,col2,col3=st.columns(
               3,
               gap="large"
            )

            col1.metric(
                "🎬 Title",
                movie.title
            )

            col2.metric(
                "📅 Release Year",
                movie.release_year
            )

            col3.metric(
                "⭐ Rating",
                movie.rating
            )

            st.markdown("<br>", unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("🎭 Director")
                st.info(movie.director)

                st.subheader("🏷 Genres")
                st.success(", ".join(movie.genre))

            with col2:
                st.subheader("👥 Cast")
                st.write(movie.cast)

            st.markdown("<br>", unsafe_allow_html=True)

            st.subheader("📝 Plot Summary")

            st.markdown(
                f"""
<div class="summary">

{movie.summary}

</div>
""",
unsafe_allow_html=True
            )

            st.markdown("<br>", unsafe_allow_html=True)

            with st.expander("📦 View Structured JSON"):
               st.json(movie.model_dump())

        except Exception as e:
            st.error(str(e))

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="footer">

Powered by <b>LangChain</b> • <b>Mistral AI</b> • <b>Streamlit</b>

</div>
""", unsafe_allow_html=True)