import whois


def whois_lookup(domain):

    try:

        w = whois.whois(domain)

        return {

            "Registrar": w.registrar,

            "Creation Date": str(w.creation_date),

            "Expiration Date": str(w.expiration_date),

            "Updated Date": str(w.updated_date),

            "Name Servers": str(w.name_servers),

            "Status": str(w.status)

        }

    except Exception:

        return {

            "WHOIS": "Unavailable"

        }