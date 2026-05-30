import matplotlib.pyplot as plt

def plot_clusters(reduced_data, clusters):

    plt.figure(figsize=(8,6))

    plt.scatter(
        reduced_data[:,0],
        reduced_data[:,1],
        c=clusters,
        cmap='viridis'
    )

    plt.title("Customer Segmentation")

    plt.xlabel("PCA 1")
    plt.ylabel("PCA 2")

    # Save graph
    plt.savefig(
        "outputs/charts/customer_segments.png"
    )

    print("\nGraph saved successfully!")

    # Show graph
    plt.show()