# Unsupervised Machine Learning Explorer

## Overview
An interactive Streamlit app for finding hidden structure in data with no labels.
Users load a sample dataset or upload their own CSV, choose which numeric columns
to use, and explore the data with three unsupervised methods: k-means clustering,
hierarchical clustering, and principal component analysis (PCA). Every plot comes
with a plain-language explanation, so it's usable without a stats background.

I built it with my own force plate data in mind: 676 countermovement jumps from
three seasons at Notre Dame. Clustering one athlete's jumps groups them into
"types of jump days" instead of types of players.

## Deployed App
https://young-unsupervised-ml.streamlit.app/

## How to Run Locally
1. Clone the repo:
   `git clone https://github.com/YOUR-USERNAME/YOUNG-Data-Science-Portfolio.git`
2. Move into the repo: `cd YOUNG-Data-Science-Portfolio`
3. Install the libraries: `pip install -r MLUnsupervisedApp/requirements.txt`
4. Run the app: `streamlit run MLUnsupervisedApp/app.py`

## Libraries
- streamlit==1.50.0
- pandas==2.3.3
- scikit-learn==1.6.1
- matplotlib==3.9.4
- scipy==1.13.1

## Data
- **Sample:** Wine dataset (UCI / OpenML), 178 wines × 13 chemical measurements,
  loaded with `sklearn.datasets.load_wine`
- **Your own:** upload any CSV; numeric columns become selectable features

## Models and Hyperparameters
All features are standardized first (toggle in the sidebar).

| Model | What it does | Adjustable in the sidebar |
|---|---|---|
| K-Means | Splits rows into k groups around centers | Number of clusters (k) |
| Hierarchical | Merges the closest groups step by step | Number of clusters, linkage method (ward, complete, average, single) |
| PCA | Compresses features into a few components | Number of components |

**Diagnostics:** an elbow plot for choosing k, a dendrogram, an explained-variance
chart, and a PCA loadings table.

## References
- Streamlit documentation: https://docs.streamlit.io
- scikit-learn, Clustering guide: https://scikit-learn.org/stable/modules/clustering.html
- scikit-learn, PCA: https://scikit-learn.org/stable/modules/decomposition.html#pca