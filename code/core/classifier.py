def classify_request(text):
    text = text.lower()

    if any(k in text for k in ["error", "not working", "failed"]):
        return "bug"

    if any(k in text for k in ["refund", "charged", "complaint"]):
        return "product_issue"

    if any(k in text for k in ["feature", "request"]):
        return "feature_request"

    return "invalid"


def classify_product(text):
    text = text.lower()

    if any(k in text for k in ["visa", "card", "payment"]):
        return "visa"

    if any(k in text for k in ["claude", "api", "model"]):
        return "claude"

    return "hackerrank"