from email_validator import validate_email, EmailNotValidError


def lookup_email(email):

    result = {}

    try:

        valid = validate_email(email, check_deliverability=False)

        result["Target"] = email
        result["Status"] = "Valid Email"
        result["Normalized Email"] = valid.normalized

        domain = valid.domain

        result["Domain"] = domain

    except EmailNotValidError as e:

        result["Target"] = email
        result["Status"] = "Invalid Email"
        result["Error"] = str(e)

    return result