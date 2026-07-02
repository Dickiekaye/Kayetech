import tldextract

def extract_features(url):

    features = {}

    # URL length
    features["url_length"] = len(url)

    # HTTPS
    features["has_https"] = 1 if url.startswith("https") else 0

    # @ symbol
    features["has_at"] = 1 if "@" in url else 0

    # Hyphen
    features["has_hyphen"] = 1 if "-" in url else 0

    # Dot count
    features["dot_count"] = url.count(".")

    # Subdomain count
    extracted = tldextract.extract(url)

    if extracted.subdomain:
        features["subdomain_count"] = len(
            extracted.subdomain.split(".")
        )
    else:
        features["subdomain_count"] = 0

    return features