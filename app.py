from flask import (
    Flask,
    render_template,
    request,
    redirect,
    send_from_directory
)

from modules.domain_lookup import lookup_domain
from modules.whois_lookup import whois_lookup
from modules.dns_lookup import dns_lookup
from modules.ip_lookup import ip_lookup
from modules.email_lookup import lookup_email
from modules.username_lookup import lookup_username
from modules.report_generator import generate_report

from modules.database import (
    save_history,
    get_statistics,
    get_history,
    delete_history,
    clear_history
)

app = Flask(__name__)

# Store latest investigation result
latest_result = {}


@app.route("/", methods=["GET", "POST"])
def dashboard():

    global latest_result

    result = {}
    search_type = ""

    if request.method == "POST":

        search_type = request.form["search_type"]
        query = request.form["query"].strip()

        print("=" * 60)
        print("Search Type :", search_type)
        print("Query       :", query)

        # ---------------- DOMAIN ---------------- #

        if search_type == "domain":

            result.update(
                lookup_domain(query)
            )

            result.update(
                whois_lookup(query)
            )

            result.update(
                dns_lookup(query)
            )

            if result.get("IP Address"):

                result.update(
                    ip_lookup(result["IP Address"])
                )

        # ---------------- EMAIL ---------------- #

        elif search_type == "email":

            result = lookup_email(query)

        # ---------------- USERNAME ---------------- #

        elif search_type == "username":

            result = lookup_username(query)

        print("\nInvestigation Result:")
        print(result)

        # Save latest result

        if result:

            latest_result = result

            save_history(
                search_type,
                query,
                str(result)
            )

    stats = get_statistics()

    return render_template(

        "dashboard.html",

        result=result,

        search_type=search_type,

        total_searches=stats["total"],

        domain_count=stats["domain"],

        email_count=stats["email"],

        username_count=stats["username"]

    )


@app.route("/history")
def history():

    rows = get_history()

    return render_template(
        "history.html",
        rows=rows
    )


@app.route("/delete/<int:search_id>")
def delete(search_id):

    delete_history(search_id)

    return redirect("/history")


@app.route("/clear-history")
def clear():

    clear_history()

    return redirect("/history")


@app.route("/about")
def about():

    return render_template(
        "about.html"
    )


@app.route("/download")
def download():

    global latest_result

    if not latest_result:

        return redirect("/")

    filename = generate_report(
        latest_result
    )

    return send_from_directory(

        "reports",

        filename,

        as_attachment=True

    )


if __name__ == "__main__":

    app.run(
        debug=True
    )