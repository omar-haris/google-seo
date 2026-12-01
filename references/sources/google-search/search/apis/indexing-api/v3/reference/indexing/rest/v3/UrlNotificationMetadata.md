<!-- source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata -->
# UrlNotificationMetadata

- [JSON representation](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/UrlNotificationMetadata#SCHEMA_REPRESENTATION)

Summary of the most recent Indexing API notifications successfully received, for a given URL.

| JSON representation ||
|---|---|
| ``` { "url": string, "latestUpdate": { object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification`) }, "latestRemove": { object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification`) } } ``` |

| Fields ||
|---|---|
| `url` | `string` URL to which this metadata refers. |
| `latestUpdate` | ``object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification`)`` Latest notification received with type `URL_UPDATED`. |
| `latestRemove` | ``object(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification`)`` Latest notification received with type `URL_REMOVED`. |