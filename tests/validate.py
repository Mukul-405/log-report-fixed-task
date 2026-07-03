import json
import os
import traceback

def create_ctrf_report(passed, error_msg=""):
    status = "passed" if passed else "failed"
    tests_count = 1
    passed_count = 1 if passed else 0
    failed_count = 0 if passed else 1
    
    ctrf = {
        "results": {
            "tool": {
                "name": "Custom Verifier"
            },
            "summary": {
                "tests": tests_count,
                "passed": passed_count,
                "failed": failed_count,
                "pending": 0,
                "skipped": 0,
                "other": 0,
                "start": 0,
                "stop": 0
            },
            "tests": [
                {
                    "name": "Validate report.json structure",
                    "status": status,
                    "duration": 0,
                    "message": error_msg
                }
            ]
        }
    }
    return ctrf

def run_validation():
    report_path = "/workspace/report.json"
    
    if not os.path.exists(report_path):
        return False, "report.json not found"
        
    try:
        with open(report_path, "r") as f:
            data = json.load(f)
            
        if "total_requests" not in data or not isinstance(data["total_requests"], int):
            return False, "total_requests missing or not an int"
            
        if "status_codes" not in data or not isinstance(data["status_codes"], dict):
            return False, "status_codes missing or not a dict"
            
        if "unique_ips" not in data or not isinstance(data["unique_ips"], int):
            return False, "unique_ips missing or not an int"
            
        return True, ""
        
    except Exception as e:
        return False, f"Exception during validation: {str(e)}"

def main():
    os.makedirs("/logs/verifier", exist_ok=True)
    
    passed, error_msg = run_validation()
    reward = "1" if passed else "0"
    
    with open("/logs/verifier/reward.txt", "w") as f:
        f.write(reward)
        
    ctrf = create_ctrf_report(passed, error_msg)
    with open("/logs/verifier/ctrf.json", "w") as f:
        json.dump(ctrf, f, indent=2)

if __name__ == "__main__":
    main()
