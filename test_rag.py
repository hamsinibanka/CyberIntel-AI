import time
import pandas as pd
from rag import ask_ai

tests = [
    ("What is phishing?", ["phishing"]),
    ("How can ransomware be prevented?", ["ransomware"]),
    ("Explain the CIA Triad.",
     ["confidentiality", "integrity", "availability"]),
    ("What is the role of a SOC analyst?", ["security"]),
    ("What is cyber threat intelligence?", ["threat"]),
    ("What is CISA Secure Our World?", ["cisa"]),
    ("What is cryptography?", ["encryption"]),
    ("What is the capital of Japan?", [])
]

results = []

print("Starting CyberIntel AI Evaluation...")

for question, keywords in tests:

    start = time.perf_counter()

    answer, sources = ask_ai(question)

    elapsed = round(time.perf_counter() - start, 2)

    answer_lower = answer.lower()

    if not keywords:
        passed = (
            len(sources) == 0
            and "do not have enough relevant information"
            in answer_lower
            and "tokyo" not in answer_lower
        )
    else:
        passed = (
            len(sources) > 0
            and all(word in answer_lower for word in keywords)
        )

    result = "PASS" if passed else "REVIEW"

    results.append({
        "Question": question,
        "Answer": answer,
        "Response Time": elapsed,
        "Retrieved Documents": len(sources),
        "Retrieved Topics": " | ".join(
            source.splitlines()[0] for source in sources
        ),
        "Result": result
    })

    print("\nQuestion:", question)
    print("Answer:", answer)
    print("Response Time:", elapsed, "seconds")
    print("Result:", result)

df = pd.DataFrame(results)

total = len(df)
passed = int((df["Result"] == "PASS").sum())
review = total - passed
rate = passed / total * 100
average = df["Response Time"].mean()

df.to_csv("evaluation_results.csv", index=False)

print("\n" + "=" * 50)
print("EVALUATION SUMMARY")
print("=" * 50)

print("Total Tests:", total)
print("Passed:", passed)
print("Needs Review:", review)
print("Test Pass Rate:", round(rate, 2), "%")
print("Average Response Time:", round(average, 2), "seconds")

print("\nResults saved to evaluation_results.csv")