import streamlit as st
import pandas as pd
import os
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(

    page_title="Books Intelligence Dashboard",

    page_icon="📊",

    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("📊 Books Intelligence Dashboard")

st.write(
    """
    Discover meaningful insights from scraped books data.

    This dashboard focuses on:
    - recommendations
    - value analysis
    - pricing intelligence
    - category quality
    - hidden gems
    - anomaly detection
    """
)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

csv_path = "exports/books_data.csv"

if not os.path.exists(csv_path):

    st.error(
        "No scraped data found."
    )

    st.stop()

df = pd.read_csv(csv_path)

# ---------------------------------------------------
# EMPTY CHECK
# ---------------------------------------------------

if df.empty:

    st.error(
        "Dataset is empty."
    )

    st.stop()

# ---------------------------------------------------
# CLEAN DATA
# ---------------------------------------------------

rating_map = {

    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["rating_number"] = df["rating"].map(
    rating_map
)

df["is_available"] = df["stock"].apply(

    lambda x:
    "In Stock"
    if "In stock" in str(x)
    else "Out of Stock"
)

# ---------------------------------------------------
# PRICE EFFICIENCY SCORE
# ---------------------------------------------------

df["price_efficiency"] = (

    df["rating_number"] /
    df["price"]
)

# ---------------------------------------------------
# OVERVIEW METRICS
# ---------------------------------------------------

st.subheader(" Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Books",
    len(df)
)

col2.metric(
    "Categories",
    df["category"].nunique()
)

col3.metric(
    "Average Rating",
    round(
        df["rating_number"].mean(),
        2
    )
)

col4.metric(
    "Average Price",
    f"£{round(df['price'].mean(), 2)}"
)

# ---------------------------------------------------
# BEST VALUE BOOKS
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Best Value Books"
)

st.write(
    """
    Books delivering the highest ratings relative to their price.
    """
)

best_value_books = df.sort_values(

    by="price_efficiency",

    ascending=False
).head(10)

st.dataframe(

    best_value_books[[
        "title",
        "category",
        "price",
        "rating",
        "price_efficiency"
    ]],

    use_container_width=True
)

# ---------------------------------------------------
# HIDDEN GEMS
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    "💎 Hidden Gems"
)

st.write(
    """
    Affordable books with strong ratings that may be overlooked.
    """
)

hidden_gems = df[

    (df["rating_number"] >= 4)
    &
    (df["price"] < df["price"].mean())

].sort_values(

    by="rating_number",

    ascending=False
).head(15)

st.dataframe(

    hidden_gems[[
        "title",
        "category",
        "price",
        "rating",
        "is_available"
    ]],

    use_container_width=True
)

# ---------------------------------------------------
# OVERPRICED BOOKS
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Potentially Overpriced Books"
)

st.write(
    """
    Expensive books with relatively low ratings.
    """
)

overpriced_books = df[

    df["rating_number"] <= 2

].sort_values(

    by="price",

    ascending=False
).head(10)

st.dataframe(

    overpriced_books[[
        "title",
        "category",
        "price",
        "rating"
    ]],

    use_container_width=True
)

# ---------------------------------------------------
# CATEGORY VALUE RANKING
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Category Value Ranking"
)

st.write(
    """
    Categories ranked by average quality relative to average price.
    """
)

category_analysis = df.groupby(
    "category"
).agg({

    "price": "mean",

    "rating_number": "mean",

    "title": "count"
}).reset_index()

category_analysis.columns = [

    "Category",

    "Average Price",

    "Average Rating",

    "Books Count"
]

category_analysis["Value Score"] = (

    category_analysis["Average Rating"] /

    category_analysis["Average Price"]
)

category_analysis = category_analysis.sort_values(

    by="Value Score",

    ascending=False
)

st.dataframe(
    category_analysis,
    use_container_width=True
)

# ---------------------------------------------------
# CATEGORY VALUE VISUALIZATION
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Category Quality vs Price"
)

fig = px.scatter(

    category_analysis,

    x="Average Price",

    y="Average Rating",

    size="Books Count",

    hover_name="Category",

    title="Category Quality vs Price"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ---------------------------------------------------
# PRICE ANOMALY DETECTION
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Price Anomaly Detection"
)

st.write(
    """
    Books significantly more expensive than their category average.
    """
)

category_avg_prices = df.groupby(
    "category"
)["price"].mean()

df["category_avg_price"] = df[
    "category"
].map(category_avg_prices)

df["price_difference"] = (

    df["price"] -
    df["category_avg_price"]
)

anomaly_books = df.sort_values(

    by="price_difference",

    ascending=False
).head(10)

st.dataframe(

    anomaly_books[[
        "title",
        "category",
        "price",
        "category_avg_price",
        "price_difference"
    ]],

    use_container_width=True
)

# ---------------------------------------------------
# CATEGORY POSITIONING MAP
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    "🧠 Category Positioning Map"
)

st.write(
    """
    Understand how categories compare in terms of:

    - average rating
    - average pricing
    - category size

    This helps identify:
    - premium categories
    - best value categories
    - weak categories
    - balanced categories
    """
)

fig = px.scatter(

    category_analysis,

    x="Average Price",

    y="Average Rating",

    size="Books Count",

    color="Value Score",

    hover_name="Category",

    text="Category",

    title="Category Intelligence Map"
)

fig.update_traces(
    textposition="top center"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ---------------------------------------------------
# BOOK SEARCH
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    "🔍 Search Books"
)

search_term = st.text_input(
    "Search by book title"
)

if search_term:

    searched_books = df[

        df["title"]
        .str.contains(
            search_term,
            case=False
        )
    ]

    st.dataframe(

        searched_books[[
            "title",
            "category",
            "price",
            "rating",
            "is_available"
        ]],

        use_container_width=True
    )

# ---------------------------------------------------
# CATEGORY FILTER
# ---------------------------------------------------

st.markdown("---")

st.subheader(
    " Explore Category"
)

categories = sorted(
    df["category"].unique()
)

selected_category = st.selectbox(

    "Select Category",

    categories
)

filtered_df = df[
    df["category"]
    == selected_category
]

st.write(
    f"Books Found: {len(filtered_df)}"
)

st.dataframe(

    filtered_df[[
        "title",
        "price",
        "rating",
        "is_available"
    ]],

    use_container_width=True
)

# ---------------------------------------------------
# RAW DATA
# ---------------------------------------------------

st.markdown("---")

with st.expander(
    "View Full Dataset"
):

    st.dataframe(
        df,
        use_container_width=True
    )

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.caption(
    "Books Intelligence Dashboard Built by DAIZY GUPTA"
)