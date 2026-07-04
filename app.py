import streamlit as st
import pandas as pd
import tempfile
import os

from Src.preprocessing import clean_text, remove_stopwords
from Src.tokenizer import word_tokenizer
from Src.vocabulary import extract_unique_words
from Src.dictionary import get_meaning
from Src.pdf_reader import extract_text_from_pdf

st.set_page_config(
    page_title="Smart Vocabulary Assistant",
    layout="wide"
)

st.markdown("""
<style>

.main{
    padding-top:20px;
}

.stButton>button{
    background-color:#4CAF50;
    color:white;
    border-radius:10px;
    height:3em;
    width:100%;
    font-size:18px;
    font-weight:bold;
}

.stDownloadButton>button{
    background-color:#2196F3;
    color:white;
    border-radius:10px;
    height:3em;
    width:100%;
}

div[data-testid="metric-container"]{
    background:#F7F7F7;
    padding:15px;
    border-radius:10px;
    border:1px solid #DDDDDD;
}

</style>
""", unsafe_allow_html=True)


st.title("Smart Vocabulary Assistant using NLP")

st.markdown("""
Automatically extract **unique and meaningful vocabulary**
from paragraphs, articles, blogs, research papers and PDFs,
then instantly display their meanings.
""")

st.divider()

st.sidebar.title("About Project")

st.sidebar.info("""
This application uses **Natural Language Processing (NLP)** to:

- Extract unique vocabulary
- Remove stopwords
- Remove duplicate words
- Retrieve meanings using WordNet
- Analyze PDF documents
""")

st.sidebar.markdown("---")

st.sidebar.success("Developed using Python • NLTK • Streamlit")


option = st.radio(

    "Choose Input Method",

    ["Paste Text", "Upload PDF"],

    horizontal=True

)


text = ""

uploaded_file = None


if option == "Paste Text":

    text = st.text_area(

        "Paste your paragraph below",

        height=250,

        placeholder="Paste article, blog, research paper..."

    )

else:

    uploaded_file = st.file_uploader(

        "Upload PDF",

        type=["pdf"]

    )

analyze = st.button(

    " Analyze Vocabulary",

    use_container_width=True
)

if analyze:

    if option == "Paste Text":

        if text.strip() == "":

            st.warning("⚠ Please enter some text.")

            st.stop()

        input_text = text

    else:

        if uploaded_file is None:

            st.warning("Please upload a PDF.")

            st.stop()

        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:

            tmp_file.write(uploaded_file.read())

            pdf_path = tmp_file.name

        input_text = extract_text_from_pdf(pdf_path)

        os.remove(pdf_path)

    with st.spinner(" Extracting vocabulary..."):

        cleaned_text = clean_text(input_text)

        tokens = word_tokenizer(cleaned_text)

        filtered_words = remove_stopwords(tokens)

        unique_words = extract_unique_words(filtered_words)

    st.success("Vocabulary extraction completed successfully!")

    vocabulary = {}

    progress = st.progress(0)

    total_words = len(unique_words)

    for i, word in enumerate(unique_words):

        vocabulary[word] = get_meaning(word)

        progress.progress((i + 1) / total_words)

    progress.empty()

    df = pd.DataFrame(

        vocabulary.items(),

        columns=["Word", "Meaning"]

    )

    df = df.sort_values("Word")

    st.divider()

    st.subheader(" Extracted Vocabulary")

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )

    st.divider()

    total_tokens = len(tokens)
    total_unique = len(unique_words)

    meanings_found = (
        df["Meaning"]
        .fillna("")
        .astype(str)
        .str.lower()
        .ne("meaning not found.")
        .sum()
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Tokens",
            total_tokens
        )

    with col2:
        st.metric(
            "Unique Words",
            total_unique
        )

    with col3:
        st.metric(
            "Meanings Found",
            meanings_found
        )

    st.divider()

    search = st.text_input(
        "Search a Word"
    )

    if search:

        filtered_df = df[
            df["Word"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(

        label="Download Results as CSV",

        data=csv,

        file_name="extracted_words.csv",

        mime="text/csv",

        use_container_width=True

    )

    output_folder = "Outputs"

    os.makedirs(output_folder, exist_ok=True)

    output_path = os.path.join(
        output_folder,
        "extracted_words.csv"
    )

    df.to_csv(
        output_path,
        index=False
    )

    st.success(
        " Results saved successfully!"
    )

    st.balloons()

st.divider()

st.markdown(
"""
<center>

### Smart Vocabulary Assistant

Built using Python, NLTK, WordNet & Streamlit

© 2026 Arpita Singh

</center>
""",
unsafe_allow_html=True
)



