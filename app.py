import streamlit as st
import requests
import os
from dotenv import load_dotenv

# ----------------------------
# Load Environment Variables
# ----------------------------
load_dotenv()

API_KEY = os.getenv("API_KEY")

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(
    page_title="News Fetcher",
    page_icon="📰",
    layout="wide"
)

# ----------------------------
# Custom CSS
# ----------------------------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#0f172a,#1e293b);
}

.main-title{
    text-align:center;
    color:white;
    font-size:55px;
    font-weight:800;
    margin-top:10px;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:35px;
}

div[data-testid="stTextInput"] input{
    border-radius:12px;
}

.stButton>button{
    width:100%;
    border-radius:12px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Header
# ----------------------------
st.markdown("<h1 class='main-title'>📰 News Fetcher</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Search the latest news from around the world</p>", unsafe_allow_html=True)

keyword = st.text_input(
    "Search Keyword",
    placeholder="AI, Python, Tesla, Cricket..."
)

# ----------------------------
# Search Button
# ----------------------------
if st.button("🔍 Search News"):

    if keyword.strip() == "":
        st.warning("Please enter a keyword.")
        st.stop()

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": keyword,
        "apiKey": API_KEY,
        "pageSize": 5,
        "language": "en",
        "sortBy": "publishedAt"
    }

    with st.spinner("Fetching latest news..."):

        response = requests.get(url, params=params)
        data = response.json()

    if data["status"] != "ok":
        st.error(data.get("message", "Something went wrong"))
        st.stop()

    articles = data["articles"]

    if len(articles) == 0:
        st.warning("No news found.")
        st.stop()

    st.success(f"Found {len(articles)} latest articles")

    # ----------------------------
    # Display Articles
    # ----------------------------

    for article in articles:

        title = article.get("title", "No Title")

        description = article.get("description") or "No description available."

        source = article.get("source", {}).get("name", "Unknown")

        image = article.get("urlToImage")

        published = article.get("publishedAt", "")[:10]

        link = article.get("url")

        with st.container(border=True):

            col1, col2 = st.columns([1,3])

            with col1:

                if image:
                    st.image(image, use_container_width=True)
                else:
                    st.image(
                        "https://via.placeholder.com/300x200.png?text=No+Image",
                        use_container_width=True
                    )

            with col2:

                st.subheader(title)

                st.caption(f"📰 {source} | 📅 {published}")

                st.write(description)

                st.link_button(
                    "📖 Read Full Article",
                    link,
                    use_container_width=False
                )

        st.write("")