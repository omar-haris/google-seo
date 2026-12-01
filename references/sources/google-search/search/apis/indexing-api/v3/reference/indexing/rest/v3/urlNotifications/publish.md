<!-- source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish -->
# Method: urlNotifications.publish

- [HTTP request](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.HTTP_TEMPLATE)
- [Request body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.request_body)
- [Response body](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.response_body)
  - [JSON representation](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.PublishUrlNotificationResponse.SCHEMA_REPRESENTATION)
- [Authorization Scopes](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#body.aspect)
- [Try it!](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish#try-it)

Notifies that a URL has been updated or deleted.

### HTTP request

`POST https://indexing.googleapis.com/v3/urlNotifications:publish`

The URL uses [Google API HTTP annotation](https://github.com/googleapis/googleapis/blob/master/google/api/http.proto) syntax.

### Request body

The request body contains an instance of `https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification`.

### Response body

If successful, the response body contains data with the following structure:
Output for urlNotifications.publish

| JSON representation ||
|---|---|
| ``` { "urlNotificationMetadata": { object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata`) } } ``` |

| Fields ||
|---|---|
| `urlNotificationMetadata` | ``object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata`)`` Description of the notification events received for this URL. |

### Authorization Scopes

Requires the following OAuth scope:

- `https://www.googleapis.com/auth/indexing`

## Try it!