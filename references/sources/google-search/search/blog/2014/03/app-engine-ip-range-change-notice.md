<!-- source: https://developers.google.com/search/blog/2014/03/app-engine-ip-range-change-notice -->
# App Engine IP Range Change Notice

Tuesday, March 18, 2014


Google uses a wide range of IP addresses for its different services, and the addresses may change
without notification.
[Google App Engine](https://cloud.google.com/products/app-engine/)
is a Platform as a Service offering which hosts a wide variety of 3rd party applications. This
post announces changes in the IP address range and headers used by the Google App Engine
`URLFetch` (outbound HTTP) and outbound sockets APIs.


While we recommend that App Engine IP ranges not be used to filter inbound requests, we are aware
that some services have created filters that rely on specific addresses. Google App Engine will be
changing its IP range beginning this month. Please see
[these instructions](https://developers.google.com/appengine/kb/general#static-ip)
to determine App Engine's IP range.


Additionally, the HTTP
[`User-Agent` header string](https://developers.google.com/appengine/docs/python/urlfetch#Python_Request_headers)
that historically allowed identification of individual App Engine applications should no longer
be relied on to identify the application. With the introduction of outbound
[sockets for App Engine](https://developers.google.com/appengine/docs/java/sockets),
applications may now make HTTP requests without using the `URLFetch` API, and those
requests may set a `User-Agent` of their own choosing.

Posted by the Google App Engine Team