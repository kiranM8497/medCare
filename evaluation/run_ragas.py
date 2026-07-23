import json
import pandas as pd

from datasets import Dataset

from ragas import evaluate

from ragas.metrics import (
    Faithfulness,
    AnswerRelevancy,
    ContextPrecision,
    ContextRecall,
)

from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings

from app.config.settings import settings


# -----------------------
# Load prediction dataset
# -----------------------

df = pd.read_csv("evaluation/predictions/baseline.csv")

dataset = Dataset.from_dict(
    {
        "question": df["question"].tolist(),
        "answer": df["answer"].tolist(),
        "contexts": df["contexts"].apply(json.loads).tolist(),
        "ground_truth": df["ground_truth"].tolist(),
    }
)


# -----------------------
# LLM
# -----------------------

llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model="llama-3.3-70b-versatile",
)

ragas_llm = LangchainLLMWrapper(llm)


# -----------------------
# Embeddings
# -----------------------

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

ragas_embeddings = LangchainEmbeddingsWrapper(
    embeddings
)


# -----------------------
# Evaluate
# -----------------------

result = evaluate(
    dataset=dataset,
    metrics=[
        Faithfulness(),
        AnswerRelevancy(),
        ContextPrecision(),
        ContextRecall(),
    ],
    llm=ragas_llm,
    embeddings=ragas_embeddings,
)


print(result)

result.to_pandas().to_csv(
    "evaluation/results/baseline_metrics.csv",
    index=False,
)

print("\nSaved metrics.")