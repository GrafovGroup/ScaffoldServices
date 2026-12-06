#!/bin/sh
# acme.sh passes the domain, key path, certificate path and CA chain in order.
# cPanel already holds the domain key. Only public certificate data is needed.
whc_chain_deploy() {
  if [ "$1" != "scaffoldservices.ca" ]; then
    echo "Unexpected cPanel deployment domain: $1" >&2
    return 1
  fi

  python3 - "$1" "$3" "$4" <<'PY'
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import quote

domain, cert_path, chain_path = sys.argv[1:]
arguments = [
    "uapi", "--output=json", "SSL", "install_ssl",
    "domain=" + domain,
    "cert=" + quote(Path(cert_path).read_text(), safe=""),
    "cabundle=" + quote(Path(chain_path).read_text(), safe=""),
]
response = subprocess.run(arguments, stdout=subprocess.PIPE, check=True)
result = json.loads(response.stdout)["result"]
if result["status"] != 1:
    raise SystemExit(result.get("errors") or "cPanel could not install the certificate.")
print("cPanel installed the certificate and chain for " + domain)
PY
}
