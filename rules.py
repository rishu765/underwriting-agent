import json

def load_rules(config_path="institution_rules.json"):
    with open(config_path, "r") as f:
        return json.load(f)


def evaluate_applicant(income_monthly, requested_loan_emi, total_existing_debt,
                        credit_score, missed_payments_last_12_months,
                        config_path="institution_rules.json"):
    rules = load_rules(config_path)

    reasons = []
    flags = []

    dti = (total_existing_debt + requested_loan_emi) / income_monthly
    if dti > rules["dti_threshold"]:
        flags.append(f"DTI ratio {dti:.2f} exceeds threshold {rules['dti_threshold']}")
    else:
        reasons.append(f"DTI ratio {dti:.2f} within acceptable threshold")

    if credit_score < rules["min_credit_score"]:
        flags.append(f"Credit score {credit_score} below minimum {rules['min_credit_score']}")
    else:
        reasons.append(f"Credit score {credit_score} meets minimum requirement")

    if missed_payments_last_12_months > rules["max_missed_payments"]:
        flags.append(f"{missed_payments_last_12_months} missed payments exceeds tolerance of {rules['max_missed_payments']}")
    else:
        reasons.append(f"Missed payments ({missed_payments_last_12_months}) within tolerance")

    if income_monthly < requested_loan_emi * rules["min_income_multiple"]:
        flags.append("Income does not meet minimum multiple of requested EMI")
    else:
        reasons.append("Income comfortably supports requested EMI")

    recommendation = "FLAG FOR REVIEW" if flags else "RECOMMEND APPROVE"

    return {
        "institution": rules["institution_name"],
        "recommendation": recommendation,
        "supporting_reasons": reasons,
        "flags": flags
    }