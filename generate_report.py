import json, os, xml.etree.ElementTree as ET
from datetime import datetime, timezone

report = {
    "job": os.environ.get("JOB_NAME"),
    "build_number": os.environ.get("BUILD_NUMBER"),
    "agent": os.environ.get("NODE_NAME"),
    "commit": os.environ.get("GIT_COMMIT"),
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "total": 0, "passed": 0, "failed": 0, "skipped": 0,
    "status": "ERROR", "tests": [],
}
try:
    root = ET.parse("reports/junit.xml").getroot()
    for case in root.iter("testcase"):
        if case.find("failure") is not None or case.find("error") is not None:
            result = "failed"
        elif case.find("skipped") is not None:
            result = "skipped"
        else:
            result = "passed"
        report["tests"].append({"name": f'{case.get("classname")}.{case.get("name")}', "result": result})
        report["total"] += 1
        report[result] += 1
    report["status"] = "PASSED" if report["failed"] == 0 and report["total"] > 0 else "FAILED"
except Exception as e:
    report["error"] = str(e)

os.makedirs("reports", exist_ok=True)
with open("reports/report.json", "w") as f:
    json.dump(report, f, indent=2)
print(json.dumps(report, indent=2))
