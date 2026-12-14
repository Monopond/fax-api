# From a fax request to a delivery result

[Choose a client](../README.md#clients) · [SOAP reference](https://github.com/Monopond/fax-api/wiki/Outgoing-Fax-SOAP-API) · [Published WSDL](https://faxapi.monopond.com/api/fax/v2.1?wsdl)

The examples below show XML payloads for a SOAP body. They contain no credentials, envelope or live destination. The WSDL describes a production service. Use the test WSDL and account supplied by Monopond Support when you are ready to make a test call.

## Prepare a submission

Suppose two recipients need the same notice. Give the request one `SendRef`, give each message its own `MessageRef`, and attach the shared document once. The sample document is the text “Example” encoded as Base64.

```xml
<fax:SendFaxRequest xmlns:fax="https://api.monopond.com/fax/soap/v2.1">
  <SendRef>notice-42</SendRef>
  <FaxMessages>
    <FaxMessage>
      <MessageRef>notice-42-a</MessageRef>
      <SendTo>EXAMPLE-A</SendTo>
    </FaxMessage>
    <FaxMessage>
      <MessageRef>notice-42-b</MessageRef>
      <SendTo>EXAMPLE-B</SendTo>
    </FaxMessage>
  </FaxMessages>
  <Documents>
    <Document>
      <FileName>notice.txt</FileName>
      <FileData>RXhhbXBsZQ==</FileData>
      <Order>0</Order>
    </Document>
  </Documents>
</fax:SendFaxRequest>
```

- Replace the placeholders only with authorized test destinations. Use fresh references for each new submission and store them with your own job ID.
- For personalized content, put documents on the individual messages instead. Check whether the client accepts raw bytes or a Base64 string to avoid double encoding.
- Generate the SOAP 1.1 envelope using your client. The operation root is in the v2.1 namespace and its children are unqualified. Use a WS-Security UsernameToken over HTTPS. Keep credentials, fax contents and full SOAP traces out of logs.

## Check a delivery

For one recipient, request results by message reference.

```xml
<fax:FaxStatusRequest xmlns:fax="https://api.monopond.com/fax/soap/v2.1">
  <MessageRef>notice-42-a</MessageRef>
  <Verbosity>results</Verbosity>
</fax:FaxStatusRequest>
```

| What you need | Reference to supply | Suggested verbosity |
| --- | --- | --- |
| One recipient’s attempts | `MessageRef` such as `notice-42-a` | `results` |
| Every recipient in one submission | `SendRef` such as `notice-42` | `send` |
| Counts across related submissions | `BroadcastRef` shared by those requests | `brief` |
| Per-message options and attempts | The narrowest appropriate reference | `all` |

A message in progress can have no attempts yet. An earlier failed attempt can be followed by a successful retry. Store attempts separately, check the current message status and reconcile the final result before marking the job delivered. For ongoing delivery updates, see the [callback guide](https://github.com/Monopond/fax-api/wiki/Outgoing-Fax-SOAP-API#iii-outbound-callback-service).

## Recover from an unexpected response

| Symptom | Next check |
| --- | --- |
| WSDL download returns an HTML page | Check the [WSDL URL](../README.md#outgoing-fax-via-soap). The XML namespace identifies the elements and the WSDL service address receives requests. |
| Request rejected before processing | Check the SOAP fault, test versus production account, UsernameToken header, element order and document encoding. |
| Timeout or HTTP 500 after submission | Preserve the references. Check callbacks and query status before resubmitting. A second submission can send a duplicate. Escalate an unresolved outcome to Support with the time, environment and reference. |
| Only totals returned | Select `send`, `details`, `results` or `all` for individual messages. |

Before using `PauseFax`, `ResumeFax` or `StopFax`, check the selected messages with `FaxStatus`. A send or broadcast reference can affect several recipients.
