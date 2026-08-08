from extract import read_applicant_docs, extract_fields
from rules import evaluate_applicant

def process_applicant(applicant_folder):
    # Step 1: read + extract structured facts from documents
    docs = read_applicant_docs(applicant_folder)
    extracted = extract_fields(docs)

    # Step 2: apply deterministic lending rules to those facts
    result = evaluate_applicant(
        income_monthly=extracted["income_monthly"],
        requested_loan_emi=extracted["requested_loan_emi"],
        total_existing_debt=extracted["total_existing_debt"],
        credit_score=extracted["credit_score"],
        missed_payments_last_12_months=extracted["missed_payments_last_12_months"]
    )

    return extracted, result


if __name__ == "__main__":
    extracted, result = process_applicant("applicants/applicant_001")

    print("=== EXTRACTED FACTS ===")
    print(extracted)

    print("\n=== RECOMMENDATION ===")
    print(f"Decision: {result['recommendation']}")
    print("\nSupporting reasons:")
    for r in result["supporting_reasons"]:
        print(f"  - {r}")
    print("\nFlags:")
    for f in result["flags"]:
        print(f"  - {f}")