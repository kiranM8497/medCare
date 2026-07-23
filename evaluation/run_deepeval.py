import json
import pandas as pd

from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric


df = pd.read_csv("evaluation/predictions/baseline.csv")

test_cases = []

for _, row in df.iterrows():

    test_case = LLMTestCase(
        input=row["question"],
        actual_output=row["answer"],
        expected_output=row["ground_truth"],
        retrieval_context=json.loads(row["contexts"]),
    )

    test_cases.append(test_case)


metric = AnswerRelevancyMetric(
    threshold=0.7,
)

evaluate(
    test_cases=test_cases,
    metrics=[metric],
)