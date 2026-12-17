# 📊 Bryce Young — Data Science Portfolio

## About This Portfolio
Code and projects for Introduction to Data Science. Includes machine learning projects and basic data cleaning projects

## At a Glance

| Project | What it is | Links |
|---|---|---|
| **Basic Streamlit App** (Update 1) | An interactive Streamlit app for exploring video game sales data with filters and charts. | [Code](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/basic_streamlit_app) |
| **Tidy Data Project** (Update 2) | Cleans 2008 Olympic medalist data into tidy format with pandas, then summarizes and visualizes it. | [Code](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/TidyData-Project) |
| **ML Streamlit App** (Update 3) | A supervised ML app that trains decision tree classifiers or regressors, shows performance metrics, and makes predictions. | [Code](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/MLStreamlitApp) · [App](https://young-data-science-portfolio-gtifiucokeftjs7ra5djlo.streamlit.app/) |
| **Unsupervised ML Explorer** (Final) | Finds hidden groups in unlabeled data with k-means, hierarchical clustering, and PCA. | [Code](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/MLUnsupervisedApp) · [App](https://young-unsupervised-ml.streamlit.app/) |

### About the Final Project
My final app moves from **supervised** learning (Update 3, where the model learns
from labeled answers) to **unsupervised** learning, where there are no answers and
the model has to find structure on its own. It reuses the same Streamlit layout
and preprocessing from my earlier apps, and adds scaling, cluster diagnostics, and
dimension reduction. I tested it on 676 of my own force plate jumps from Notre Dame.



## 🎮 Video Game Sales — Basic Streamlit App
Explore how successful your favorite video games are! Use the filters in the sidebar to narrow down the results.
- Folder: [`basic_streamlit_app/`](basic_streamlit_app/)
- Details and run instructions: see the [app README](basic_streamlit_app/README.md)


## 🏅 Tidy Data Project — 2008 Olympic Medalists
This project aims to clean up data from winners at the 2008 Olympics in order to better interpret what the data is telling us. This lets us understand which sports won the most medals, by how much, how men and women compare, etc. 
- Folder: [`TidyData-Project/`](TidyData-Project/)
- Details: see the [project README](TidyData-Project/README.md)

## Machine Learning Streamlit App
With this app, users can pick sample data or upload a CSV. Then the user chooses the target variable for the model to predict and sets the hyperparameters with the sliders. The app then displays metrics and a confusion matrix with the given inputs.

Building this app grew my understanding on ML. It helped me understand how different prediction models are used for different circumstances. Also, my understanding on how to make models good at predicting data instead of memorizing their training set.

This app fits my portfolio because it combines interactive Python and prediction models to make an useful app.

- [App folder](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/MLStreamlitApp)
- [Live app](https://young-data-science-portfolio-gtifiucokeftjs7ra5djlo.streamlit.app/)

**Other projects:** [Portfolio Update 1](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/basic_streamlit_app) · [Portfolio Update 2](https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio/tree/main/TidyData-Project)
---
### Repository Structure 
```
YOUNG-Data-Science-Portfolio/
├── README.md
├── .gitignore
├── basic_streamlit_app/      # Update 1: Video game sales app
├── TidyData-Project/         # Update 2: Olympic medalists tidy data
├── MLStreamlitApp/           # Update 3: Supervised ML app
└── MLUnsupervisedApp/        # Final: Unsupervised ML explorer 
```
      


---

### How to Run
Each project folder has its own README with setup and run instructions.

---


