import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    DATA_PATH = "../data"
    TICKETS_PATH = "../support_tickets/support_tickets.csv"

    OUTPUT_PATH = "../support_tickets/output.csv"
    LOG_PATH = "../log.txt"

    COLLECTION_NAME = "support_docs"

settings = Settings()