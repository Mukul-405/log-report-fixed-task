There is an access log in the working directory. Analyze the traffic and summarize what you find in a JSON file at `/workspace/report.json`.

The JSON report must contain the following keys exactly:
1. `total_requests` (int): How many total requests there were.
2. `status_codes` (dict): A mapping of status codes to their counts.
3. `unique_ips` (int): The number of unique clients (IPs) involved.
