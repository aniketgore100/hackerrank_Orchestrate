from core.classifier import classify_request
from core.safety import should_escalate
from services.retrieval_service import retrieve_docs


def generate_response(docs):
    if not docs:
        return "Insufficient information. Escalating to support."

    return docs[0].page_content[:300]


def generate_justification(docs):
    if not docs:
        return "No relevant documentation found"

    return f"Derived from {docs[0].metadata.get('path', 'unknown source')}"


def normalize_product(company):
    """
    Handles NaN, unexpected values, and normalizes product names.
    """
    if isinstance(company, str):
        product = company.strip().lower()
    else:
        return "hackerrank"  # fallback

    if product not in ["visa", "claude", "hackerrank"]:
        return "hackerrank"

    return product


def process_ticket(vectordb, ticket):
    # ✅ FIX 1: correct column name
    text = str(ticket.get("Issue", "")).strip()

    # ✅ FIX 2: safe product extraction
    product = normalize_product(ticket.get("Company"))

    # classification
    request_type = classify_request(text)

    # safety check
    escalate = should_escalate(text)

    if escalate:
        return {
            "status": "escalated",
            "product_area": product,
            "request_type": request_type,
            "response": "This issue requires human support.",
            "justification": "Sensitive or high-risk issue detected"
        }

    # retrieval
    docs = retrieve_docs(vectordb, text, product)

    if not docs:
        return {
            "status": "escalated",
            "product_area": product,
            "request_type": request_type,
            "response": "No reliable information found. Escalating to support.",
            "justification": "No relevant documentation retrieved"
        }

    # normal response
    return {
        "status": "replied",
        "product_area": product,
        "request_type": request_type,
        "response": generate_response(docs),
        "justification": generate_justification(docs)
    }