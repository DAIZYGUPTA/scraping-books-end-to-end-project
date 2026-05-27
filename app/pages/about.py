import streamlit as st

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(

    page_title="About Project",

    page_icon="📘",

    layout="wide"
)

# ---------------------------------------------------
# TITLE
# ---------------------------------------------------

st.title(" About This Project")

st.write(
    """
    A professional end-to-end web scraping and analytics platform
    built using Selenium, BeautifulSoup, pandas, and Streamlit.
    """
)

# ---------------------------------------------------
# PROJECT OVERVIEW
# ---------------------------------------------------

st.markdown("---")

st.header(" Project Overview")

st.write(
    """
    This project allows users to:

    - scrape books dynamically
    - select single or multiple categories
    - download datasets
    - analyze books intelligently
    - discover best-value books
    - compare categories
    - explore ratings and pricing
    """
)

# ---------------------------------------------------
# TECH STACK
# ---------------------------------------------------

st.markdown("---")

st.header(" Technologies Used")

tech_data = {

    "Technology": [

        "Python",
        "Selenium",
        "BeautifulSoup",
        "Streamlit",
        "pandas",
        "Plotly",
        "dotenv"
    ],

    "Purpose": [

        "Core Programming",
        "Browser Automation",
        "HTML Parsing",
        "Frontend UI",
        "Data Analysis",
        "Visualizations",
        "Environment Variables"
    ]
}

st.table(tech_data)

# ---------------------------------------------------
# PROJECT ARCHITECTURE
# ---------------------------------------------------

st.markdown("---")

st.header(" Project Architecture")

st.code(
    """
scraping-books-end-to-end-project/
│
├── app/
├── scraper/
├── config/
├── utils/
├── exports/
├── images/
├── logs/
└── notebooks/
    """
)

# ---------------------------------------------------
# FEATURES
# ---------------------------------------------------

st.markdown("---")

st.header(" Features")

features = [

    "Dynamic category selection",

    "Multi-category scraping",

    "Headless browser support",

    "Image downloading",

    "CSV + JSON export",

    "Interactive analytics dashboard",

    "Book recommendation insights",

    "Search functionality",

    "Professional modular architecture",

    "Logging system"
]

for feature in features:

    st.write(f" {feature}")

# ---------------------------------------------------
# FUTURE IMPROVEMENTS
# ---------------------------------------------------

st.markdown("---")

st.header(" Future Improvements")

future_features = [

    "Playwright integration",

    "Async scraping",

    "Database storage",

    "Docker support",

    "Cloud deployment",

    "Recommendation engine",

    "User authentication",

    "API integration"
]

for item in future_features:

    st.write(f" {item}")

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------


st.markdown("""
<div style='text-align:center; padding:12px;'>
    <p style='font-size:18px; font-weight:600; color:white;'>
         Built using Python & Streamlit by 
        <span style='color:#00BFFF;'>DAIZY GUPTA</span>
    </p>
</div>
""", unsafe_allow_html=True)
