<!-- source: https://developers.google.com/webmaster-tools/v1/sites/add -->
**Requires [authorization](https://developers.google.com/webmaster-tools/v1/sites/add.md.txt#auth)**

Adds a site to the set of the user's sites in Search Console.
[Try it now](https://developers.google.com/webmaster-tools/v1/sites/add.md.txt#try-it).

> [!NOTE]
> Platform properties (`sc-creator-profile:` URLs) can't be added or deleted through the API. Use one of the [available verification methods](https://support.google.com/webmasters/answer/34592) to add a platform property.

## Request

### HTTP request

```
PUT https://www.googleapis.com/webmasters/v3/sites/siteUrl
```

### Parameters

| Parameter name | Value | Description |
|---|---|---|
| **Path parameters** |||
| `siteUrl` | `string` | The URL of the property to add. **Examples:** `http://www.example.com/` (for a URL-prefix property) or `sc-domain:example.com` (for a Domain property) |

### Authorization

This request requires authorization with the following scope ([read more about authentication and authorization](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing.md.txt)).

| Scope |
|---|
| `https://www.googleapis.com/auth/webmasters` |

### Request body

Do not supply a request body with this method.

## Response

If successful, this method returns an empty response body.

## Try it!


Use the APIs Explorer below to call this method on live data and see the response.