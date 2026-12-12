<!-- source: https://developers.google.com/webmaster-tools/v1/sitemaps/get -->
# Sitemaps: get

**Requires [authorization](https://developers.google.com/webmaster-tools/v1/sitemaps/get.md.txt#auth)**

Retrieves information about a specific sitemap.
[Try it now](https://developers.google.com/webmaster-tools/v1/sitemaps/get.md.txt#try-it).

## Request

### HTTP request

```
GET https://www.googleapis.com/webmasters/v3/sites/siteUrl/sitemaps/feedpath
```

### Parameters

| Parameter name | Value | Description |
|---|---|---|
| **Path parameters** |||
| `feedpath` | `string` | The URL of the actual sitemap. For example: `http://www.example.com/sitemap.xml` |
| `siteUrl` | `string` | The URL of the property as defined in Search Console. For example: `http://www.example.com/` ([URL-prefix](https://support.google.com/webmasters/answer/34592#url_prefix_prop_tips) property), or `sc-domain:example.com` ([Domain](https://support.google.com/webmasters/answer/34592#domain_property) property). |

### Authorization

This request requires authorization with at least one of the following scopes ([read more about authentication and authorization](https://developers.google.com/webmaster-tools/v1/how-tos/authorizing.md.txt)).

| Scope |
|---|
| `https://www.googleapis.com/auth/webmasters.readonly` |
| `https://www.googleapis.com/auth/webmasters` |

### Request body

Do not supply a request body with this method.

## Response

If successful, this method returns a [Sitemaps resource](https://developers.google.com/webmaster-tools/v1/sitemaps.md.txt#resource) in the response body.

## Try it!


Use the APIs Explorer below to call this method on live data and see the response.