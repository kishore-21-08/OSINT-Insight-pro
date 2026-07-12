import dns.resolver


def dns_lookup(domain):

    records = {}

    try:

        answers = dns.resolver.resolve(domain, "A")

        records["A Records"] = ", ".join(
            str(r) for r in answers
        )

    except:

        records["A Records"] = "Not Found"

    try:

        answers = dns.resolver.resolve(domain, "MX")

        records["MX Records"] = ", ".join(
            str(r.exchange) for r in answers
        )

    except:

        records["MX Records"] = "Not Found"

    try:

        answers = dns.resolver.resolve(domain, "NS")

        records["Name Servers"] = ", ".join(
            str(r.target) for r in answers
        )

    except:

        records["Name Servers"] = "Not Found"

    return records