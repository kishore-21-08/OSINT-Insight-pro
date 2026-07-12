import requests


def ip_lookup(ip):

    try:

        url = f"http://ip-api.com/json/{ip}"

        response = requests.get(url, timeout=10)

        data = response.json()

        if data.get("status") != "success":
            return {"IP Lookup": "Failed"}

        return {
            "Country": data.get("country"),
            "Region": data.get("regionName"),
            "City": data.get("city"),
            "ISP": data.get("isp"),
            "Latitude": data.get("lat"),
            "Longitude": data.get("lon"),
            "Timezone": data.get("timezone")
        }

    except Exception as e:

        print("IP Lookup Error:", e)

        return {
            "IP Lookup": "Failed"
        }