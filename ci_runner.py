import sys
from main import report

def ci_check(report):
    if report["regression_detected"]:
        print("❌ REGRESSION DETECTED")
        sys.exit(1)

    if not report["rule_results"]["pass"]:
        print("❌ RULE VALIDATION FAILED")
        sys.exit(1)

    print("✅ ALL CHECKS PASSED")
    sys.exit(0)

if __name__ == "__main__":
    ci_check(report)
