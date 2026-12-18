<div align="center">

# Caelib's Data Sheet

**This Data Set is an interactive Streamlit web application that lets people visualize, manage, and query global COVID-19 country statistics with an integrated AI assistant.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://livemdxac-my.sharepoint.com/:v:/g/personal/ck851_live_mdx_ac_uk/IQBPXCEsn0vDT4xPzGRYucFIAQhQnzjCHOavP6xbwBgDkvA?e=em8jBl) 

<img src="screenshots/dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

I made Caelib's Data Set because raw COVID-19 numbers can be confusing and hard to search through on their own. It is built for students, researchers, or anyone who wants an easy way to look up country stats, update records, and ask an AI questions in plain English. All the data—including cases, deaths, and population for 229 countries—comes straight from the disease.sh Open Disease Data API.

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using Groq LLM API
- **External data** – fetched and loaded automatically from disease.sh API and CSV

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/Caelib07/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="screenshots/login_page.png" alt="Login page" width="400"> <img src="screenshots/Ai_page.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # login / home
├── auth.py              # CLI login
├── pages/
│   ├── 1_Data.py        # data table
│   ├── 2_Dashboard.py   # charts
│   ├── 3_Manage.py      # add/edit/delete
│   └── 4_Ask_AI.py      # AI chat
├── app_model/
│   ├── __init__.py
│   ├── db.py            # DB connection
│   ├── schema.py        # tables
│   ├── users.py         # auth
│   ├── records.py       # CRUD
│   ├── session.py       # session state
│   └── ai.py            # AI logic
├── tests/
│   └── test_project.py  # tests
├── DATA/                # CSV and DB
├── screenshots/
├── fetch_data.py        # API fetch
├── load_data.py         # load to DB
├── .streamlit/
│   └── secrets.toml     # API key
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

**Caelib Kisa-Dhadwal** · M01120441 · [GitHub](https://github.com/Caelib07)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** [disease.sh Open Disease Data API](https://disease.sh/v3/covid-19/countries)
- **Libraries:** [requests](https://docs.python-requests.org/en/latest/index.html),  [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** Used for debugging errors (e.g., pytest imports) and sorting out formatting issues that i came across for my images etc. all code was checked and run manually.