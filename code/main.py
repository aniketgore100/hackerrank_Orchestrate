import pandas as pd
from tqdm import tqdm

from config.settings import settings
from utils.loader import load_markdown_documents
from services.rag_service import build_vector_store
from pipelines.triage_pipeline import process_ticket


def main():
    docs = load_markdown_documents(settings.DATA_PATH)
    vectordb = build_vector_store(docs)

    df = pd.read_csv(settings.TICKETS_PATH)

    outputs = []

    for idx, row in tqdm(df.iterrows(), total=len(df)):
        result = process_ticket(vectordb, row)

        outputs.append({
           "ticket_id": idx,
            **result
        })

    out_df = pd.DataFrame(outputs)
    out_df.to_csv(settings.OUTPUT_PATH, index=False)

    print("✅ Done")


if __name__ == "__main__":
    main()