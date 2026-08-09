import os
import json
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def read_applicant_docs(applicant_folder):
    docs = {}
    for filename in os.listdir(applicant_folder):
        filepath = os.path.join(applicant_folder, filename)
        with open(filepath, "r") as f:
            docs[filename] = f.read()
    return docs

def extract_fields(docs):
    combined_text = "\n\n---\n\n".join(
        f"DOCUMENT: {name}\n{content}" for name, content in docs.items()
    )

    prompt = f"""You are extracting structured data from loan applicant documents.

Read the documents below and extract ONLY these fields as JSON, with no extra text:
- income_monthly (net monthly income, as a number, no currency symbols)
- requested_loan_emi (the applicant's estimated monthly EMI for the requested loan, as a number)
- total_existing_debt (sum of all EXISTING EMI/debt obligations already being paid, as a number — do NOT include the new requested loan)
- credit_score (as a number)
- missed_payments_last_12_months (count, as a number)

Documents:
{combined_text}

Respond with ONLY valid JSON, no markdown formatting, no explanation."""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )

    raw_text = response.content[0].text
    return json.loads(raw_text)


if __name__ == "__main__":
    docs = read_applicant_docs("applicants/applicant_001")
    extracted = extract_fields(docs)
    print(json.dumps(extracted, indent=2))