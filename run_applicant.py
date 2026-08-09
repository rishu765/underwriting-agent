from extract import read_applicant_docs, extract_fields
from rules import evaluate_applicant

def process_applicant(applicant_folder):
    docs = read_applicant_docs(applicant_folder)
    extracted = extract_fields(docs)

    result = evaluate_applicant(
        income_monthly=extracted["income_monthly"],
        requested_loan_emi=extracted["requested_loan_emi"],
        total_existing_debt=extracted["total_existing_debt"],
        credit_score=extracted["credit_score"],
        missed_payments_last_12_months=extracted["missed_payments_last_12_months"]
    )

    return extracted, result


def print_report(applicant_id, extracted, result):
    print(f"\n{'='*50}")
    print(f"APPLICANT: {applicant_id}")
    print(f"{'='*50}")
    print(f"Income (monthly):       Rs. {extracted['income_monthly']:,}")
    print(f"Requested EMI:          Rs. {extracted['requested_loan_emi']:,}")
    print(f"Existing debt:          Rs. {extracted['total_existing_debt']:,}")
    print(f"Credit score:           {extracted['credit_score']}")
    print(f"Missed payments (12mo): {extracted['missed_payments_last_12_months']}")
    print(f"\nRECOMMENDATION: {result['recommendation']}")
    if result["supporting_reasons"]:
        print("\nSupporting reasons:")
        for r in result["supporting_reasons"]:
            print(f"  ✓ {r}")
    if result["flags"]:
        print("\nFlags:")
        for f in result["flags"]:
            print(f"  ⚠ {f}")


if __name__ == "__main__":
    applicant_ids = ["applicant_001", "applicant_002", "applicant_003"]

    for applicant_id in applicant_ids:
        extracted, result = process_applicant(f"applicants/{applicant_id}")
        print_report(applicant_id, extracted, result)