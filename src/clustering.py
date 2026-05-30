from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

def apply_kmeans(data, n_clusters=3):

    model = KMeans(n_clusters=n_clusters, random_state=42)

    clusters = model.fit_predict(data)

    return model, clusters

def apply_pca(data):

    pca = PCA(n_components=2)

    reduced_data = pca.fit_transform(data)

    return reduced_data