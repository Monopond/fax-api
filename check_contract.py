"""Compare the reviewed SOAP contract with local client checkouts or a WSDL file."""

import argparse
import hashlib
import json
from pathlib import Path

# Reviewed v2.1 WSDL. Ignore outer whitespace and Windows checkout line endings.
WSDL_SHA256 = "4786b357d3bc67a1e36badebf5cd628ae5ff932274d0ae56d0532eb7b6fba77b"
FIXTURES = {
    "java": "prod/prod/prod.wsdl",
    "php": "faxapi-v2.wsdl",
    "python": "pymonopond/tests/faxapi-v2.wsdl",
    "ruby": "src/fax-v2.1.wsdl",
}
PROXY = "fax-api-client-csharp-VS2010-v2.1/fax-api-client-csharp/MonopondSOAPClient.cs"


def check_wsdl(path):
    data = path.read_bytes().replace(b"\r\n", b"\n").strip()
    digest = hashlib.sha256(data).hexdigest()
    return {"matches": digest == WSDL_SHA256, "sha256": digest}


def check_proxy(path):
    source = path.read_text(encoding="utf-8-sig")
    endpoint = 'ProductionEndpoint = "https://faxapi.monopond.com/api/fax/v2.1";' in source
    namespace = 'Namespace="https://api.monopond.com/fax/soap/v2.1"' in source
    return {"matches": endpoint and namespace, "endpoint": endpoint, "namespace": namespace}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clients", type=Path, help="parent of the five client checkouts")
    parser.add_argument("--wsdl", type=Path, help="downloaded v2.1 service description")
    args = parser.parse_args()
    if args.clients is None and args.wsdl is None:
        parser.error("provide --clients or --wsdl or both")

    checks = {}
    if args.wsdl is not None:
        checks["service"] = (check_wsdl, args.wsdl)
    if args.clients is not None:
        for name, fixture in FIXTURES.items():
            checks[name] = (check_wsdl, args.clients / f"fax-api-client-{name}" / fixture)
        checks["csharp"] = (check_proxy, args.clients / "fax-api-client-csharp" / PROXY)

    results = {}
    for name, (check, path) in checks.items():
        try:
            results[name] = check(path)
        except (OSError, UnicodeError) as error:
            results[name] = {"error": type(error).__name__}
    print(json.dumps(results, sort_keys=True))
    if any("error" in result for result in results.values()):
        return 1
    return 0 if all(result["matches"] for result in results.values()) else 2


if __name__ == "__main__":
    raise SystemExit(main())
