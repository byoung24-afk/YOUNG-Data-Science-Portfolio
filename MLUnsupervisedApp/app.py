import streamlit as st
import pandas as pd
from sklearn.datasets import load_wine 
from sklearn.preprocessing import StandardScaler 
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import linkage, dendrogram

st.title("Unsupervised ML Explorer")
st.subheader("Pick your data and features in the sidebar, then explore the clusters below.") 
st.sidebar.header("Settings")

#Radio button for user to select dataset
choice = st.sidebar.radio("Choose your dataset:", ["Sample dataset (Wine)", "Upload my own CSV"]) 

if choice == "Upload my own CSV":
    uploaded = st.sidebar.file_uploader("Upload a CSV", type="csv")  # upload box
    if uploaded is None:
        st.stop()             # pause the app until a file arrives
    df = pd.read_csv(uploaded)
else:
    wine = load_wine(as_frame=True)  # use the sample dataset if user didn't upload one
    df = wine.frame.drop(columns=["target"])  # turn the file into a DataFrame
st.dataframe(df.head())  # show the first 5 rows of the dataset

df = df.dropna(axis=1, thresh=len(df) * 0.5) # drop columns with more than 50% missing values
df = df.dropna() # drop missing values

num_cols = df.select_dtypes(include="number").columns.tolist()
features = st.sidebar.multiselect("Choose features", num_cols, default=num_cols[:6])

if len(features) < 2:
        st.warning("Pick at least 2 features.")
        st.stop()
X = df[features]
scale = st.sidebar.checkbox("Standardize features", value=True)
if scale:
     X = pd.DataFrame(StandardScaler().fit_transform(X), columns=features, index=X.index)

st.header("K-Means Clustering")
k = st.sidebar.slider("Number of clusters (k)", 2, 10, 3)   # hyperparameter
km = KMeans(n_clusters=k, n_init=10, random_state=42)
df["KMeans_Cluster"] = km.fit_predict(X)                    # label every row

# Elbow plot: try k = 1..10 and record inertia (how spread out the groups are)
inertias = [KMeans(n_clusters=i, n_init=10, random_state=42).fit(X).inertia_ for i in range(1, 11)]
fig, ax = plt.subplots()
ax.plot(range(1, 11), inertias, marker="o")
ax.set_xlabel("k"); ax.set_ylabel("Inertia")
st.pyplot(fig)
st.caption("Elbow plot: inertia is how far points sit from their cluster center. "
           "Pick the k where the line bends and stops dropping fast.")

# Cluster scatter: squash features to 2D with PCA just so we can draw it
pts = PCA(n_components=2).fit_transform(X)
fig2, ax2 = plt.subplots()
ax2.scatter(pts[:, 0], pts[:, 1], c=df["KMeans_Cluster"], cmap="tab10", s=15)
ax2.set_xlabel("PC1"); ax2.set_ylabel("PC2")
st.pyplot(fig2)
st.caption("Each dot is one row, colored by its k-means cluster. Groups that sit apart are well separated.")

st.write("Cluster averages (original units):")
st.dataframe(df.groupby("KMeans_Cluster")[features].mean().round(2))

st.header("Hierarchical Clustering")
link = st.sidebar.selectbox("Linkage method", ['ward', 'complete', 'average', 'single']) # hyperparameter
h_k = st.sidebar.slider("Hierarchical clusters", 2, 10, 3)  # hyperparameter

hc = AgglomerativeClustering(n_clusters=h_k, linkage=link)
df["HC_Cluster"] = hc.fit_predict(X)

fig3, ax3 = plt.subplots(figsize=(10, 4))
dendrogram(linkage(X, method=link), truncate_mode="lastp", p=30, ax=ax3) # show last 30 merges
ax3.set_ylabel('Merge distance')
st.pyplot(fig3)
st.caption("Dendrogram: each join is two groups merging. Tall vertical lines means very different groups were joined." 
           "Cutting the tree across the tallest gap gives a natural number of clusters.")

st.write("Rows per clustr:")
st.dataframe(df["HC_Cluster"].value_counts().sort_index())

st.header("Principal Component Analysis (PCA)")
n_comp = st.sidebar.slider("PCA components", 2, len(features), 2)   # hyperparameter
pca = PCA(n_components=n_comp)
pcs = pca.fit_transform(X)

# Explained variance: how much info each component keeps
fig4, ax4 = plt.subplots()
ax4.bar(range(1, n_comp + 1), pca.explained_variance_ratio_)
ax4.plot(range(1, n_comp + 1), pca.explained_variance_ratio_.cumsum(), marker="o", color="black")
ax4.set_xlabel("Component"); ax4.set_ylabel("Share of variance")
st.pyplot(fig4)
st.caption("Bars show how much of the data's variation each component keeps; the line is the running total. "
           "If the first 2 components reach ~70%+, a 2D plot is a fair summary of the data.")

# PCA scatter colored by k-means cluster
fig5, ax5 = plt.subplots()
ax5.scatter(pcs[:, 0], pcs[:, 1], c=df["KMeans_Cluster"], cmap="tab10", s=15)
ax5.set_xlabel("PC1"); ax5.set_ylabel("PC2")
st.pyplot(fig5)
st.caption("Each dot is a row plotted on the first two components, colored by k-means cluster.")

# Loadings: which features drive each component
st.write("Loadings (bigger number, positive or negative = feature matters more):")
st.dataframe(pd.DataFrame(pca.components_.T, index=features,
                          columns=[f"PC{i}" for i in range(1, n_comp + 1)]).round(2))