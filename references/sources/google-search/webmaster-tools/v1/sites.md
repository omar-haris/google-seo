<!-- source: https://developers.google.com/webmaster-tools/v1/sites -->
<br />

For a list of [methods](https://developers.google.com/webmaster-tools/v1/sites.md.txt#methods) for this resource, see the end of this page.

## Resource representations

Contains permission level information about a Search Console site. For more information, see [Permissions in Search Console](https://support.google.com/webmasters/answer/2451999).

```
{
  "siteUrl": string,
  "permissionLevel": string,
  "platformProperty": {
    "platform": string,
    "handle": string
  }
}
```

| Property name | Value | Description | Notes |
|---|---|---|---|
| `permissionLevel` | `string` | The user's permission level for the site. <br /> Acceptable values are: - "`siteFullUser`" - "`siteOwner`" - "`siteRestrictedUser`" - "`siteUnverifiedUser`" |   |
| `siteUrl` | `string` | The URL of the property. **Examples:** `http://www.example.com/` (for a URL-prefix property), `sc-domain:example.com` (for a Domain property), or `sc-creator-profile:tiktok.com/user/xyz` (for a TikTok platform property). |   |
| `platformProperty` | `object` | Information about a platform property. Set only for platform properties (when `siteUrl` starts with `sc-creator-profile:`). |   |
| `platformProperty.platform` | `string` | The content platform. <br /> Supported values: - "`youtube`" - "`instagram`" - "`tiktok`" - "`x`" |   |
| `platformProperty.handle` | `string` | \[*Optional*\] The profile handle on the platform. |   |

## Methods

[add](https://developers.google.com/webmaster-tools/v1/sites/add.md.txt)
:   Adds a site to the set of the user's sites in Search Console.

[delete](https://developers.google.com/webmaster-tools/v1/sites/delete.md.txt)
:   Removes a site from the set of the user's Search Console sites.

[get](https://developers.google.com/webmaster-tools/v1/sites/get.md.txt)
:   Retrieves information about specific site.

[list](https://developers.google.com/webmaster-tools/v1/sites/list.md.txt)
:   Lists the user's Search Console sites.