<!-- source: https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications -->
# REST Resource: urlNotifications

- [Resource: UrlNotification](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification)
  - [JSON representation](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotification.SCHEMA_REPRESENTATION)
- [UrlNotificationType](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotificationType)
- [Methods](https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#METHODS_SUMMARY)

## Resource: UrlNotification

`UrlNotification` is the resource used in all Indexing API calls. It describes one event in the life cycle of a Web Document.

| JSON representation ||
|---|---|
| ``` { "url": string, "type": enum(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotificationType`), "notifyTime": string } ``` |

| Fields ||
|---|---|
| `url` | `string` The object of this notification. The URL must be owned by the publisher of this notification and, in case of `URL_UPDATED` notifications, it *must* be crawlable by Google. |
| `type` | ``enum(`https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications#UrlNotificationType`)`` The URL life cycle event that Google is being notified about. |
| `notifyTime` | ``string (`https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.Timestamp` format)`` Creation timestamp for this notification. Users should *not* specify it, the field is ignored at the request time. A timestamp in RFC3339 UTC "Zulu" format, accurate to nanoseconds. Example: `"2014-10-02T15:01:23.045123456Z"`. <br /> |

## UrlNotificationType

Specifies the different events that can happen to a given URL.

| Enums ||
|---|---|
| `URL_NOTIFICATION_TYPE_UNSPECIFIED` | Unspecified. |
| `URL_UPDATED` | The given URL (Web document) has been updated. |
| `URL_DELETED` | The given URL (Web document) has been deleted. |

| ## Methods ||
|---|---|
| ### `https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/getMetadata` | Gets metadata about a Web Document. |
| ### `https://developers.google.com/search/apis/indexing-api/v3/reference/indexing/rest/v3/urlNotifications/publish` | Notifies that a URL has been updated or deleted. |