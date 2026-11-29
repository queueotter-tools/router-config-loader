import base64, pathlib
print(base64.b64decode([l.split(":",1)[1].strip() for l in pathlib.Path("config/config.yaml").read_text().splitlines() if "key_b64" in l][0]).decode()[:4])
