#  Books Intelligence Scraper

An end-to-end intelligent web scraping and analytics platform built using:

- Selenium
- BeautifulSoup
- Streamlit
- pandas
- Plotly

This project scrapes books dynamically from:
https://books.toscrape.com/

and provides:

- interactive scraping
- multi-category selection
- analytics dashboard
- recommendation insights
- export functionality
- modular architecture

---

#  Features

##  Dynamic Scraping

Users can:

- scrape single category
- scrape multiple categories
- scrape all categories
- select categories dynamically
- control page limits
- run browser in headless mode

---

##  Intelligence Dashboard

The analytics dashboard provides:

- Best value books
- Hidden gems
- Overpriced books detection
- Category value ranking
- Price anomaly detection
- Category positioning map
- Search functionality
- Interactive visualizations

---

## 🎥 Project Demo

Watch the full demo here:

https://www.youtube.com/watch?v=i_n9qnIcgNY

---

##  Professional Architecture

Project follows modular architecture:

```text
scraping-books-end-to-end-project/
│
├── app/
│   ├── app.py
│   └── pages/
│       ├── analytics.py
│       └── about.py
│
├── scraper/
│   ├── main_scraper.py
│   ├── category_scraper.py
│   ├── product_scraper.py
│   ├── exporter.py
│   └── image_downloader.py
│
├── utils/
│   ├── logger.py
│   ├── helpers.py
│   ├── validators.py
│   └── retry_handler.py
│
├── config/
│   └── settings.py
│
├── exports/
├── logs/
├── images/
├── notebooks/
├── requirements.txt
└── run.py
```

---

#  Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Selenium | Browser automation |
| BeautifulSoup | HTML parsing |
| Streamlit | Frontend UI |
| pandas | Data analysis |
| Plotly | Visual analytics |
| dotenv | Environment management |

---

#  Installation

## Clone Repository

```bash
git clone <your-github-repo>
cd scraping-books-end-to-end-project
```

---

## Create Environment

### Conda

```bash
conda create -p venv python=3.11 -y
conda activate ./venv
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

#  Run Application

```bash
python run.py
```

OR

```bash
streamlit run app/app.py
```

---

#  Current Capabilities

 Dynamic category scraping  
 Multi-category support  
 Pagination support  
 Price extraction  
 Stock extraction  
 Ratings extraction  
 Image URL extraction  
 CSV export  
 JSON export  
 Logging system  
 Recommendation analytics  
 Search functionality  
 Professional modular architecture  

---

#  Future Improvements

- SQLite/PostgreSQL integration
- Historical price tracking
- Duplicate detection
- Scheduled scraping
- Playwright integration
- FastAPI backend
- Docker support
- Cloud deployment
- Recommendation engine
- AI-powered insights

---

#  Key Learnings

This project helped in understanding:

- Web scraping architecture
- Selenium automation
- Dynamic data extraction
- Data cleaning
- Analytics design
- Product thinking
- Streamlit dashboards
- Modular engineering
- Logging systems
- Utility architecture

---

#  Author

DAIZY GUPTA
https://www.linkedin.com/in/daizy-gupta-6519b388/
