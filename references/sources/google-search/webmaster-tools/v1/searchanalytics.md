<!-- source: https://developers.google.com/webmaster-tools/v1/searchanalytics -->
# Search Analytics

<br />

For a list of [methods](https://developers.google.com/webmaster-tools/v1/searchanalytics.md.txt#methods) for this resource, see the end of this page.

## Resource representations

There is no persistent data associated with this resource.

## Methods

[query](https://developers.google.com/webmaster-tools/v1/searchanalytics/query.md.txt)

:   Query your search traffic data with filters and parameters that you define. The method returns zero or more rows grouped by the row keys (dimensions) that you define. You must define a date range of one or more days.

    When date is one of the dimensions, any days without data are omitted from the result list. To learn which days have data, issue a query without filters grouped by date, for the date range of interest.

    Results are sorted by click count descending. If two rows have the same click count, they are sorted in an arbitrary way.

    See the [python sample](https://developers.google.com/webmaster-tools/v1/how-tos/search_analytics.md.txt) for calling this method.

    The API is bounded by internal limitations of Search Console and does not guarantee to return all
    data rows but rather top ones.

    [See limits to the amount of data available](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data.md.txt#data_limits).
    **JSON POST Example:**

    ```
    POST https://www.googleapis.com/webmasters/v3/sites/https%3A%2F%2Fwww.example.com%2F/searchAnalytics/query?key={MY_API_KEY}
    {
      "startDate": "2015-04-01",
      "endDate": "2015-05-01",
      "dimensions": ["country","device"]
    }
    ```