import os

def load_markdown_documents(base_path):
    docs = []

    for source in ["claude", "hackerrank", "visa"]:
        source_path = os.path.join(base_path, source)

        for root, _, files in os.walk(source_path):
            for file in files:
                if file.endswith(".md"):
                    with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                        docs.append({
                            "text": f.read(),
                            "source": source,
                            "path": file
                        })

    return docs