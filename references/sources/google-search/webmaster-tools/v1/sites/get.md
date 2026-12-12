<!-- source: https://developers.google.com/webmaster-tools/v1/sites/get -->
**Requires [authorization](https://developers.google.com/webmaster-tools/v1/sites/get.md.txt#auth)**

Retrieves information about specific site.
[Try it now](https://developers.google.com/webmaster-tools/v1/sites/get.md.txt#try-it).

## Request

### HTTP request

```
GET https://www.googleapis.com/webmasters/v3/sites/siteUrl
```

### Parameters

| Parameter name | Value | Description |
|---|---|---|
| **Path parameters** |||
| `siteUrl` | `string` | The URL of the property to retrieve, as defined by Search Console. **Examples:** `http://www.example.com/` (for a URL-prefix property), `sc-domain:example.com` (for a Domain property), or `sc-creator-profile:tiktok.com/user/xyz` (for a TikTok platform property). |

### Authorization

This request requires authorization with at least one of the following scopes ([read more about authentication and authorization](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing.md.txt)).

| Scope |
|---|
| `https://www.googleapis.com/auth/webmasters.readonly` |
| `https://www.googleapis.com/auth/webmasters` |

### Request body

Do not supply a request body with this method.

## Response

If successful, this method returns a [Sites resource](https://developers.google.com/webmaster-tools/v1/sites.md.txt#resource) in the response body.

## Try it!


Use the APIs Explorer below to call this method on live data and see the response.