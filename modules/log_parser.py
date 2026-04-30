import re

# IP адреса
IP_REGEX = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"

# SHA256 (64 hex символа)
SHA256_REGEX = r"\b[a-fA-F0-9]{64}\b"


def parse_log(file_path):
    """
    Читает лог и извлекает IP и SHA256
    """

    ips = set()
    hashes = set()

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            ips.update(re.findall(IP_REGEX, line))
            hashes.update(re.findall(SHA256_REGEX, line))

    return {
        "ips": list(ips),
        "hashes": list(hashes)
    }
