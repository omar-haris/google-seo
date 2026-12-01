<!-- source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata -->
# Method: urlNotifications.getMetadata

- [HTTP request](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#body.HTTP_TEMPLATE)
- [Query parameters](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#body.QUERY_PARAMETERS)
- [Request body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#body.request_body)
- [Response body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#body.response_body)
- [Authorization Scopes](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#body.aspect)
- [Try it!](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata#try-it)

Gets metadata about a Web Document. This method can *only* be used to query URLs that were previously seen in successful Indexing API notifications. Includes the latest `UrlNotification` received via this API.

### HTTP request

`GET https://indexing.googleapis.com/v3/urlNotifications/metadata`

The URL uses [Google API HTTP annotation](https://github.com/googleapis/googleapis/blob/master/google/api/http.proto) syntax.

### Query parameters

| Parameters ||
|---|---|
| `url` | `string` URL that is being queried. |

### Request body

The request body must be empty.

### Response body

If successful, the response body contains an instance of `https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata`.

### Authorization Scopes

Requires the following OAuth scope:

- `https://www.googleapis.com/auth/indexing`

## Try it!