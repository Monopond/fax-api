# Monopond Fax API

## Outgoing fax via SOAP

The [outgoing API guide](https://github.com/Monopond/fax-api/wiki/Outgoing-Fax-SOAP-API) covers authentication, single and broadcast submissions, status queries and message controls. You can schedule transmissions and configure sender identification, retries, resolution, headers and blocking filters such as Australia's DNCR and the UK's FPS.

| SOAP v2.1 | Value |
| --- | --- |
| Production WSDL | [Download the service description](https://faxapi.monopond.com/api/fax/v2.1?wsdl) |
| Production service | `https://faxapi.monopond.com/api/fax/v2.1` |
| XML namespace | `https://api.monopond.com/fax/soap/v2.1` |

Use the service address from the WSDL for SOAP requests. The namespace identifies XML elements. Ask Monopond Support for a test WSDL and credentials. Production submissions can deliver real faxes and incur charges. Check status before retrying an uncertain submission.

## Clients

Each repository describes its runtime requirements and the operations it wraps. Start with its offline checks before connecting to a service.

- [C#](https://github.com/Monopond/fax-api-client-csharp)
- [Java](https://github.com/Monopond/fax-api-client-java)
- [PHP](https://github.com/Monopond/fax-api-client-php)
- [Python](https://github.com/Monopond/fax-api-client-python)
- [Ruby](https://github.com/Monopond/fax-api-client-ruby)

The [Perl repository](https://github.com/Monopond/fax-api-client-perl) is a placeholder with no implementation.

### Check for contract changes

With Python 3.10+ and all five client repositories checked out next to this repository, run the following from the repository root.

```sh
python3 check_contract.py --clients ..
```

To compare the published WSDL with the same reviewed version, download it to a temporary file. This sends a public GET without credentials.

```sh
wsdl=$(mktemp) || exit 1
curl -fsS 'https://faxapi.monopond.com/api/fax/v2.1?wsdl' -o "$wsdl" && python3 check_contract.py --wsdl "$wsdl"
```

Both options can be combined. The JSON report covers the requested inputs. Exit 0 means they match, 1 means an input could not be read and 2 indicates a difference. The four WSDL checksums are sensitive to formatting except for outer whitespace and line endings. The C# check only looks for the endpoint and namespace in the proxy source.

Review a changed WSDL before updating the checksum. Compare operations, types and binding addresses, refresh affected fixtures or proxies, and run the client tests. A matching checksum alone cannot verify behavior.

## Incoming fax via REST

The [incoming API guide](https://github.com/Monopond/fax-api/wiki/Incoming-Fax-REST-API) covers number availability, subscriptions, email delivery and result notifications. Incoming fax uses a separate REST API.
