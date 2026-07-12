import socket


def lookup_domain(domain):

    result = {}

    try:

        ip = socket.gethostbyname(domain)

        result["Target"] = domain
        result["IP Address"] = ip

        hostname = socket.getfqdn(domain)

        result["Hostname"] = hostname

        result["Status"] = "Reachable"

    except Exception:

        result["Target"] = domain
        result["Status"] = "Not Reachable"

    return result