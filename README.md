# CST1510_CW2
# Global COVID-19 Data Explorer & AI Assistant

A multi-page Streamlit web application for exploring, managing, and querying global COVID-19 country statistics (`cases`, `deaths`, and `population` across 229 countries and territories). Built for students, researchers, and analysts who want interactive data filtering, CRUD record management, and an AI data assistant in one app.

**Data:** [disease.sh Open Disease Data API](https://disease.sh/v3/covid-19/countries)

## Run it

```bash
python -m pip install -r requirements.txt
python fetch_data.py        # get the data from the API
python load_data.py         # put it in the database
streamlit run main.py       # start the app