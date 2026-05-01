HIGH_RISK = [
    "fraud",
    "unauthorized",
    "hacked",
    "charged",
    "refund",
    "payment failed"
]

def should_escalate(text):
    text = text.lower()
    return any(k in text for k in HIGH_RISK)