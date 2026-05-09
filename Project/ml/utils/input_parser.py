import re

def extract_features(prompt):
    prompt = prompt.lower()
    features = {}

    # match "5 years", "5 year", "5 yrs"
    exp_match = re.search(r'(\d+)\s*(year|years|yr|yrs)', prompt)
    if exp_match:
        features["experience_years"] = int(exp_match.group(1))

    return features