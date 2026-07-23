import pandas as pd
import json
from app.services.rag_service import RAGService

rag = RAGService()

df = pd.read_csv("evaluation/golden_dataset.csv")

rows = []

for _, row in df.iterrows():

    question = row["question"]
    ground_truth = row["ground_truth"]

    response = rag.ask(question)

    answer = response["answer"]

    contexts = [
        chunk.text
        for chunk in response["chunks"]
    ]

    rows.append(
        {
            "question": question,
            "ground_truth": ground_truth,
            "answer": answer,
            "contexts": json.dumps(contexts),
        }
    )

prediction_df = pd.DataFrame(rows)

prediction_df.to_csv(
    "evaluation/predictions/baseline.csv",
    index=False,
)

print("Prediction file created.")