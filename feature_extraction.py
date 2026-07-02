from urllib.parse import urlparse

def extract_features(url):

    features = {}

    # URL length
    features["URL_Length"] = len(url)

    # HTTPS check
    features["Has_HTTPS"] = 1 if url.startswith("https") else 0

    # Presence of @ symbol
    features["Has_At_Symbol"] = 1 if "@" in url else 0

    # Presence of hyphen
    features["Has_Hyphen"] = 1 if "-" in url else 0

    # Number of dots
    features["Dot_Count"] = url.count(".")

    return features