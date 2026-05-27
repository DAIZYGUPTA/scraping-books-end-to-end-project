import streamlit as st
import pandas as pd
import time
import os
import sys

# ---------------------------------------------------
# FIX IMPORT PATH
# ---------------------------------------------------

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

# ---------------------------------------------------
# IMPORTS
# ---------------------------------------------------

from config.settings import (
    REQUEST_DELAY
)

from scraper.main_scraper import (
    run_scraper
)

from scraper.exporter import (
    export_csv,
    export_json
)

from utils.logger import logger

from utils.helpers import (
    shorten_text
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(

    page_title="Books Scraper",

    page_icon="📚",

    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title("📚 Interactive Books Scraper")

st.write(
    """
    Scrape books dynamically using:

    - Selenium
    - BeautifulSoup
    - Streamlit
    - pandas
    """
)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.header("⚙️ Scraper Settings")

# ---------------------------------------------------
# CATEGORY LIST
# ---------------------------------------------------

categories = [

    "Travel",
    "Mystery",
    "Historical Fiction",
    "Sequential Art",
    "Classics",
    "Philosophy",
    "Romance",
    "Womens Fiction",
    "Fiction",
    "Childrens",
    "Religion",
    "Nonfiction",
    "Music",
    "Default",
    "Science Fiction",
    "Sports and Games",
    "Add a comment",
    "Fantasy",
    "New Adult",
    "Young Adult",
    "Science",
    "Poetry",
    "Paranormal",
    "Art",
    "Psychology",
    "Autobiography",
    "Parenting",
    "Adult Fiction",
    "Humor",
    "Horror",
    "History",
    "Food and Drink",
    "Christian Fiction",
    "Business",
    "Biography",
    "Thriller",
    "Contemporary",
    "Spirituality",
    "Academic",
    "Self Help",
    "Historical",
    "Christian",
    "Suspense",
    "Short Stories",
    "Novels",
    "Health",
    "Politics",
    "Cultural",
    "Erotica",
    "Crime"
]

# ---------------------------------------------------
# SEARCH BAR
# ---------------------------------------------------

search_term = st.sidebar.text_input(
    "🔍 Search Categories"
)

filtered_categories = [

    category

    for category in categories

    if search_term.lower()
    in category.lower()
]

# ---------------------------------------------------
# MULTISELECT
# ---------------------------------------------------

selected_categories = st.sidebar.multiselect(

    "📚 Select Categories",

    filtered_categories
)

# ---------------------------------------------------
# SELECT ALL
# ---------------------------------------------------

select_all = st.sidebar.checkbox(
    "✅ Select All Categories"
)

if select_all:

    selected_categories = categories

# ---------------------------------------------------
# EXPORT FORMAT
# ---------------------------------------------------

export_format = st.sidebar.radio(

    "📁 Export Format",

    ["CSV", "JSON"]
)

# ---------------------------------------------------
# PAGE LIMIT
# ---------------------------------------------------

max_pages = st.sidebar.slider(

    "📄 Maximum Pages Per Category",

    min_value=1,

    max_value=50,

    value=2
)

# ---------------------------------------------------
# HEADLESS MODE
# ---------------------------------------------------

headless_mode = st.sidebar.checkbox(

    "🕶️ Run Browser Headless",

    value=False
)

# ---------------------------------------------------
# ACTIVE SETTINGS
# ---------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.subheader(
    "⚙️ Active Configuration"
)

st.sidebar.write(
    f"Request Delay: {REQUEST_DELAY}s"
)

st.sidebar.write(
    f"Headless Mode: {headless_mode}"
)

# ---------------------------------------------------
# SCRAPE BUTTON
# ---------------------------------------------------

scrape_button = st.sidebar.button(
    "🚀 Start Scraping"
)

# ---------------------------------------------------
# SIDEBAR INFO
# ---------------------------------------------------

st.sidebar.markdown("---")

st.sidebar.info(
    """
    📚 Interactive Books Scraper

    Built with:
    - Streamlit
    - Selenium
    - BeautifulSoup
    - pandas
    """
)

# ---------------------------------------------------
# MAIN AREA
# ---------------------------------------------------

st.subheader("📚 Selected Categories")

if selected_categories:

    st.write(selected_categories)

else:

    st.warning(
        "Please select at least one category."
    )

# ---------------------------------------------------
# SCRAPE ACTION
# ---------------------------------------------------

if scrape_button:

    if not selected_categories:

        st.error(
            "Please select categories."
        )

    else:

        logger.info(
            "Scraping started."
        )

        # ---------------------------------------------
        # TIMER START
        # ---------------------------------------------

        start_time = time.time()

        # ---------------------------------------------
        # PROGRESS BAR
        # ---------------------------------------------

        progress_bar = st.progress(0)

        status_text = st.empty()

        status_text.text(
            "Initializing scraper..."
        )

        progress_bar.progress(10)

        # ---------------------------------------------
        # SCRAPING
        # ---------------------------------------------

        with st.spinner(
            "Scraping books..."
        ):

            status_text.text(
                "Launching Selenium browser..."
            )

            progress_bar.progress(30)

            df = run_scraper(

                selected_categories,

                max_pages,

                headless=headless_mode
            )

            status_text.text(
                "Processing scraped data..."
            )

            progress_bar.progress(80)

        time.sleep(1)

        progress_bar.progress(100)

        status_text.text(
            "Scraping completed!"
        )

        # ---------------------------------------------
        # TIMER END
        # ---------------------------------------------

        end_time = time.time()

        total_time = round(
            end_time - start_time,
            2
        )

        # ---------------------------------------------
        # EMPTY DATA CHECK
        # ---------------------------------------------

        if df.empty:

            logger.error(
                "No data scraped."
            )

            st.error(
                "No data scraped."
            )

            st.stop()

        logger.info(
            f"Scraping completed. Books: {len(df)}"
        )

        # ---------------------------------------------
        # SUCCESS MESSAGE
        # ---------------------------------------------

        st.success(
            "✅ Scraping completed successfully!"
        )

        st.info(
            f"⏱️ Scraping completed in {total_time} seconds."
        )

        # ---------------------------------------------
        # METRICS
        # ---------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Books Scraped",
            len(df)
        )

        col2.metric(
            "Categories",
            len(selected_categories)
        )

        col3.metric(
            "Export Format",
            export_format
        )

        # ---------------------------------------------
        # DATA PREVIEW
        # ---------------------------------------------

        st.markdown("---")

        st.subheader(
            "📖 Scraped Books Preview"
        )

        st.dataframe(

            df,

            use_container_width=True,

            height=500
        )

        # ---------------------------------------------
        # TOTAL BOOKS
        # ---------------------------------------------

        st.write(
            f"### Total Books Scraped: {len(df)}"
        )

        # ---------------------------------------------
        # IMAGE PREVIEW
        # ---------------------------------------------

        st.markdown("---")

        st.subheader(
            "🖼️ Sample Book Covers"
        )

        sample_images = df.head(5)

        cols = st.columns(5)

        for idx, (_, row) in enumerate(
            sample_images.iterrows()
        ):

            with cols[idx]:

                st.image(

                    row["image_url"],

                    use_container_width=True
                )

                st.caption(

                    shorten_text(
                        row["title"],
                        30
                    )
                )

        # ---------------------------------------------
        # DOWNLOAD BUTTONS
        # ---------------------------------------------

        st.markdown("---")

        st.subheader(
            "⬇️ Download Data"
        )

        logger.info(
            "Exporting files..."
        )

        # ---------------------------------------------
        # EXPORT FILES
        # ---------------------------------------------

        csv_path = export_csv(df)

        json_path = export_json(df)

        # ---------------------------------------------
        # READ FILE CONTENT
        # ---------------------------------------------

        with open(
            csv_path,
            "rb"
        ) as file:

            csv_data = file.read()

        with open(
            json_path,
            "rb"
        ) as file:

            json_data = file.read()

        # ---------------------------------------------
        # DOWNLOAD BUTTONS
        # ---------------------------------------------

        st.download_button(

            label="Download CSV",

            data=csv_data,

            file_name="books_data.csv",

            mime="text/csv"
        )

        st.download_button(

            label="Download JSON",

            data=json_data,

            file_name="books_data.json",

            mime="application/json"
        )

        logger.info(
            "Files exported successfully."
        )

        # ---------------------------------------------
        # RAW DATA
        # ---------------------------------------------

        st.markdown("---")

        with st.expander(
            "View Raw Data"
        ):

            st.write(df)


# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.markdown("---")

st.markdown("""
<div style='text-align:center; padding-top:8px;'>
    <span style='font-size:15px; color:#E5E5E5; font-weight:600;'>
        Built by <span style='color:#4FC3F7;'>DAIZY GUPTA</span>
    </span>
</div>
""", unsafe_allow_html=True)