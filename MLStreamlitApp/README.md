# Machine Learning Model Trainer

## Overview
With this app, users can pick sample data or upload a CSV, choose a target variable,
and set hyperparameters with sliders. If the target is a category, the app trains a
Decision Tree Classifier and shows metrics and a confusion matrix. If the target is
a number, it switches to a Decision Tree Regressor and shows MAE, RMSE, R², and a
residual plot. Users can also enter their own values to make a prediction.

## Deployed App
[Open the app](https://young-data-science-portfolio-gtifiucokeftjs7ra5djlo.streamlit.app/)

## How to Run Locally
1. Clone the repo: `git clone https://github.com/byoung24-afk/YOUNG-Data-Science-Portfolio`
2. Go into the folder: `cd YOUNG-Data-Science-Portfolio/MLStreamlitApp`
3. Install libraries: `pip install -r requirements.txt`
4. Run: `streamlit run app.py`

## Libraries
- streamlit==1.50.0
- pandas==2.3.3
- scikit-learn==1.6.1
- matplotlib==3.9.4

## Data
[Palmer Penguins from TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2020/2020-07-28), plus the option to upload your own CSV.

## Models & Hyperparameters
This model uses Decision Tree Classifier or Decision Tree Regressor, depending on the target. The max_depth slider allows you to choose how deep the tree goes ranging from 1-10. The min_samples_split slider allows you to choose how many rows are required for the tree to split again; ranging from 2-20.



## References
- [Streamlit docs](https://docs.streamlit.io)
- [scikit-learn DecisionTreeClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html)