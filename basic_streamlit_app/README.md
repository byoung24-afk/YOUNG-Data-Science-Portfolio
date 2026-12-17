# 🎮 Video Game Sales Explorer

## Overview
With this app, you can explore how successful your favorite video games are!
Use the filters in the sidebar to narrow down the results:
- **Genre dropdown:** filters games by the genre you select
- **Platform dropdown:** filters games by console (e.g., Wii, PS2, Xbox 360)
- **Year slider:** shows only games released in the range you pick
- **Interactive table:** displays the filtered results

## Deployed App
Not deployed. Run locally (see below).

## How to Run Locally
1. Clone the repo: `git clone https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio.git`
2. Move into the repo: `cd YOUNG-Data-Science-Portfolio`
3. Install the libraries: `pip install -r basic_streamlit_app/requirements.txt`
4. Run the app: `streamlit run basic_streamlit_app/main.py`

## Libraries
- streamlit 1.50.0
- pandas 2.3.3

## Data
- **Source:** [Video Game Sales dataset on Kaggle](https://www.kaggle.com/datasets/gregorysmith/videogamesales)
- **What's in it:** Each row is one game on one platform, with its name, release year,
  genre, publisher, and sales (millions of copies) for North America, Europe, Japan,
  other regions, and worldwide.

## References
- Streamlit documentation: https://docs.streamlit.io
- pandas documentation: https://pandas.pydata.org/docs/