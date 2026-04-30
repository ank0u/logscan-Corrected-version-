import requests

BASE_URL = "https://www.virustotal.com/api/v3"


def check_ip(ip, api_key=None):
    """
    Проверка IP через VirusTotal
    """

    if not api_key:
        return mock_result()

    url = f"{BASE_URL}/ip_addresses/{ip}"
    headers = {"x-apikey": api_key}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return parse_response(response.json())
    else:
        return {"status": "error", "detections": 0}


def check_hash(file_hash, api_key=None):
    """
    Проверка SHA256
    """

    if not api_key:
        return mock_result()

    url = f"{BASE_URL}/files/{file_hash}"
    headers = {"x-apikey": api_key}

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return parse_response(response.json())
    else:
        return {"status": "error", "detections": 0}


def parse_response(data):
    """
    Разбор ответа VirusTotal
    """

    stats = data["data"]["attributes"]["last_analysis_stats"]
    malicious = stats.get("malicious", 0)

    return {
        "status": "malicious" if malicious > 0 else "clean",
        "detections": malicious
    }


# Детерминированный mock
def mock_result():
    return {
        "status": "clean",
        "detections": 0
    }
