import json
import re
from collections import Counter

paths, ips, status_codes = Counter(), set(), Counter()
total = 0
with open("/workspace/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        parts = line.split()
        if len(parts) > 0:
            ips.add(parts[0])
        
        # Example format: 192.168.1.1 - - [01/Jan/2026:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1234
        # We can extract the status code which is usually the part after the request string
        # A simple robust way is to use regex or split on '" ' and take the first item
        try:
            status_part = line.split('" ')[1]
            status_code = status_part.split()[0]
            if status_code.isdigit():
                status_codes[status_code] += 1
        except IndexError:
            pass

        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1

with open("/workspace/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0] if paths else None,
            "status_codes": dict(status_codes)
        },
        out,
    )
print("wrote /workspace/report.json")
