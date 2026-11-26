import joblib
from sklearn.cluster import KMeans

FEATURES = ["x_km", "y_km"]


def train_model(df, k=6, seed=42, n_init=10):
    """Train a K-means model on the provided DataFrame.

    Args:
        df: DataFrame containing the acts of crime.
        k: Number of clusters for K-means.
        seed: Random seed for reproducibility.
        n_init: Number of times the k-means algorithm will be run with different centroid seeds.
    """
    kmeans = KMeans(n_clusters=k, random_state=seed, n_init=n_init)
    kmeans.fit(df[FEATURES])

    return kmeans


def save_model(model, path):
    """Save the trained model to a file.

    Args:
        model: The trained K-means model."""

    joblib.dump(model, path)


def load_model(path):
    """Load a trained model from a file.

    Args:"""

    model = joblib.load(path)
    return model
