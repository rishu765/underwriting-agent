# Credit history schema (fields we expect to extract from an applicant's credit history document)
# credit_score: int (300-850)
# total_existing_debt: float (monthly currency amount)
# missed_payments_last_12_months: int
# credit_utilization_percent: float (0-100)
# length_of_credit_history_months: int

# Lending rules (Stage 1 - hardcoded, single institution)
DTI_THRESHOLD = 0.43              # Debt-to-income ratio ceiling
MIN_CREDIT_SCORE = 600            # Below this -> flag for review
MAX_MISSED_PAYMENTS = 2           # More than this in last 12mo -> flag for review
MIN_INCOME_MULTIPLE = 3           # Income should be at least N x monthly EMI, sanity check


def evaluate_applicant(income_monthly, requested_loan_emi, total_existing_debt,
                        credit_score, missed_payments_last_12_months):
    """
    Applies Stage 1 lending rules to applicant facts.
    Returns a recommendation + reasoning, not a final decision.
    """
    reasons = []
    flags = []

    dti = (total_existing_debt + requested_loan_emi) / income_monthly
    if dti > DTI_THRESHOLD:
        flags.append(f"DTI ratio {dti:.2f} exceeds threshold {DTI_THRESHOLD}")
    else:
        reasons.append(f"DTI ratio {dti:.2f} within acceptable threshold")

    if credit_score < MIN_CREDIT_SCORE:
        flags.append(f"Credit score {credit_score} below minimum {MIN_CREDIT_SCORE}")
    else:
        reasons.append(f"Credit score {credit_score} meets minimum requirement")

    if missed_payments_last_12_months > MAX_MISSED_PAYMENTS:
        flags.append(f"{missed_payments_last_12_months} missed payments exceeds tolerance of {MAX_MISSED_PAYMENTS}")
    else:
        reasons.append(f"Missed payments ({missed_payments_last_12_months}) within tolerance")

    if income_monthly < requested_loan_emi * MIN_INCOME_MULTIPLE:
        flags.append("Income does not meet minimum multiple of requested EMI")
    else:
        reasons.append("Income comfortably supports requested EMI")

    recommendation = "FLAG FOR REVIEW" if flags else "RECOMMEND APPROVE"

    return {
        "recommendation": recommendation,
        "supporting_reasons": reasons,
        "flags": flags
    }
    
    
if __name__ == "__main__":
    result = evaluate_applicant(
        income_monthly=80000,
        requested_loan_emi=15000,
        total_existing_debt=10000,
        credit_score=650,
        missed_payments_last_12_months=1
    )
    print(result)