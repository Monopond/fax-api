# Monopond Fax API

Start with an [offline example](#clients) to see how a fax request is built. To receive faxes, use the [incoming REST API](#incoming-fax-via-rest).

## Outgoing fax via SOAP

1. Prepare a message for each destination and attach a document. Save the references before sending.
2. Ask Monopond Support for a test WSDL and test credentials. Use the test service address for all trial submissions.
3. Submit a test message with `SendFax`. Check its outcome using a callback or `FaxStatus`. A successful submission only means the request was accepted.

The [integration guide](docs/outgoing.md) walks through references, delivery attempts and troubleshooting. The [full SOAP reference](https://github.com/Monopond/fax-api/wiki/Outgoing-Fax-SOAP-API) documents the eight operations, callback format and message settings.

| SOAP v2.1 | Value |
| --- | --- |
| Production WSDL | [Download the service description](https://faxapi.monopond.com/api/fax/v2.1?wsdl) |
| Production service | `https://faxapi.monopond.com/api/fax/v2.1` |
| XML namespace | `https://api.monopond.com/fax/soap/v2.1` |

Use the service address from the WSDL for SOAP requests. The namespace identifies XML elements. Ask Monopond Support for a test WSDL and credentials. Production submissions can deliver real faxes and incur charges. Check status before retrying an uncertain submission.

## Clients

Each link opens a walk-through with installation and test commands. Run the preview from the relevant repository after installing its dependencies.

| Example | Runtime | First offline preview |
| --- | --- | --- |
| [Python](https://github.com/Monopond/fax-api-client-python#try-it-offline) | Python 3.10+ | `python examples/prepare.py` |
| [PHP](https://github.com/Monopond/fax-api-client-php#try-it-offline) | PHP 8 with SOAP | `php examples/prepare.php` |
| [Ruby](https://github.com/Monopond/fax-api-client-ruby) | Ruby 3.4 and Bundler | From `src`, run `bundle exec ruby main.rb` |
| [Java](https://github.com/Monopond/fax-api-client-java#build-and-preview-requests) | JDK 17+, Maven 3.9+ | `mvn -q test-compile exec:java` |
| [C#](https://github.com/Monopond/fax-api-client-csharp#preview-requests-offline) | .NET Framework 4.8 or Mono | Run the sample project to print a status request |
| [Perl](https://github.com/Monopond/fax-api-client-perl) | Perl 5.16+ | `perl examples/status.pl` generates status XML only |

### Check for contract changes

With Python 3.10+ and the Java, PHP, Python, Ruby and C# repositories checked out next to this repository, run the following from the repository root.

```sh
python3 check_contract.py --clients ..
```

To compare the published WSDL with the same reviewed version, download it to a temporary file. The Perl example has no bundled WSDL or generated proxy. This command sends a public GET without credentials.

```sh
wsdl=$(mktemp) || exit 1
trap 'rm -f "$wsdl"' EXIT
curl -fsS 'https://faxapi.monopond.com/api/fax/v2.1?wsdl' -o "$wsdl" && python3 check_contract.py --wsdl "$wsdl"
```

Both options can be combined. The JSON report covers the requested inputs. Exit 0 means they match, 1 means an input could not be read and 2 indicates a difference. The four WSDL checksums are sensitive to formatting except for outer whitespace and line endings. The C# check only looks for the endpoint and namespace in the proxy source.

Review a changed WSDL before updating the checksum. Compare operations, types and binding addresses, refresh affected fixtures or proxies, and run the client tests. A matching checksum alone cannot verify behavior.

## Incoming fax via REST

The [incoming API guide](https://github.com/Monopond/fax-api/wiki/Incoming-Fax-REST-API) covers number availability, subscriptions, email delivery and result notifications. Incoming fax uses a separate REST API.
