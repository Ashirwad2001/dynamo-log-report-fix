Read the Apache-style access log located at /app/access.log and generate a JSON summary report.

Write the output to the following absolute path:

/app/report.json

The JSON object must contain exactly three keys:

- total_requests (integer): the total number of valid log entries.
- unique_ips (integer): the number of unique client IP addresses.
- top_path (string): the request path that appears most frequently in the log.

Success criteria:

1. /app/report.json exists and is valid JSON containing exactly the keys total_requests, unique_ips, and top_path.
2. total_requests equals the total number of non-empty log lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the request path with the highest occurrence count.