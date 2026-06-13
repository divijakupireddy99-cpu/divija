import streamlit as st
import requests
from datetime import datetime


# -----------------------------
# API CONFIGURATION
# -----------------------------

API_URL = "https://newsapi.org/v2/top-headlines"
API_KEY = "a3f417b116fa4104b3c547e8ee9d32e1"


# -----------------------------
# STREAMLIT PAGE SETTINGS
# -----------------------------

st.set_page_config(
    page_title="News Explorer",
    page_icon="📰",
    layout="wide"
)


st.title("📰 Advanced News Explorer")
st.write("Fetch and filter live news headlines using News API")


# -----------------------------
# FUNCTION TO FETCH NEWS
# -----------------------------

@st.cache_data(ttl=600)
def get_news(country, category, keyword, page_size):

    params = {
        "apiKey": API_KEY,
        "country": country,
        "category": category,
        "pageSize": page_size
    }


    if keyword:
        params["q"] = keyword


    response = requests.get(
        API_URL,
        params=params
    )


    data = response.json()


    if data["status"] == "ok":
        return data["articles"]

    else:
        st.error(data.get("message"))
        return []



# -----------------------------
# SIDEBAR FILTERS
# -----------------------------

st.sidebar.header("🔎 Filter News")


countries = {
    "United States": "us",
    "India": "in",
    "United Kingdom": "gb",
    "Canada": "ca",
    "Australia": "au",
    "Germany": "de"
}


country_name = st.sidebar.selectbox(
    "Select Location",
    list(countries.keys())
)


country = countries[country_name]


categories = {
    "All": None,
    "Business": "business",
    "Entertainment": "entertainment",
    "Health": "health",
    "Science": "science",
    "Sports": "sports",
    "Technology": "technology"
}


category_name = st.sidebar.selectbox(
    "Select Topic",
    list(categories.keys())
)


category = categories[category_name]



keyword = st.sidebar.text_input(
    "Search Keywords",
    placeholder="Example: AI, Cricket, Tesla"
)


number = st.sidebar.slider(
    "Number of Articles",
    min_value=5,
    max_value=50,
    value=10
)



# -----------------------------
# FETCH BUTTON
# -----------------------------

if st.sidebar.button("Fetch News 🚀"):


    articles = get_news(
        country,
        category,
        keyword,
        number
    )


    if len(articles) == 0:

        st.warning(
            "No news articles found"
        )

    else:


        st.success(
            f"{len(articles)} articles loaded"
        )


        # -----------------------------
        # DISPLAY NEWS
        # -----------------------------

        for article in articles:


            st.divider()


            col1, col2 = st.columns(
                [1, 2]
            )


            with col1:

                if article["urlToImage"]:

                    st.image(
                        article["urlToImage"],
                        use_container_width=True
                    )


            with col2:


                st.subheader(
                    article["title"]
                )


                st.write(
                    article.get(
                        "description",
                        "No description available"
                    )
                )


                st.caption(
                    f"""
                    Source: {article['source']['name']}
                    
                    Published:
                    {article['publishedAt']}
                    """
                )


                st.link_button(
                    "Read Full Article",
                    article["url"]
                )



# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.caption(
    "Powered by News API"
)