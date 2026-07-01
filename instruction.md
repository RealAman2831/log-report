There is an access log at /app/access.log, in Apache Common Log Format (one request per
line: client IP, timestamp, request line, status code, response size).

Parse it and write a summary report to /app/report.json as a single JSON object with
exactly these fields:

  total_requests: integer, the total number of request lines in the log
  unique_ips: integer, the number of distinct client IP addresses
  top_path: string, the single request path that appears most often

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. total_requests exactly equals the number of requests in /app/access.log.
3. unique_ips exactly equals the number of distinct client IP addresses in the log.
4. top_path exactly equals the most-requested path in the log.