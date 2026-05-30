from src.data_preprocessing import load_data, preprocess_data
from src.rfm_analysis import create_rfm
from src.clustering import apply_kmeans, apply_pca
from src.visualization import plot_clusters
from src.utils import create_folders, show_basic_info, save_clustered_data

def main():

    # Create output folders
    create_folders()

    # Load dataset
    df = load_data("data/mall_customers.csv")

    # Show basic info
    show_basic_info(df)

    print("\nDataset:")
    print(df.head())

    # RFM Analysis
    rfm = create_rfm(df)

    print("\nRFM Analysis:")
    print(rfm.head())

    # Preprocessing
    scaled_data = preprocess_data(df)

    # Clustering
    model, clusters = apply_kmeans(scaled_data)

    df['Cluster'] = clusters

    # Save results
    save_clustered_data(df)

    print("\nClustered Data:")
    print(df[['CustomerName', 'Cluster']])

    # PCA
    reduced_data = apply_pca(scaled_data)

    # Visualization
    plot_clusters(reduced_data, clusters)

if __name__ == "__main__":
    main()