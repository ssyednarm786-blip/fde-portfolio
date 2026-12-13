import json, sys

CONTRACT = {"line_id": str, "plan": str, "active": bool, "data_gb": int}

def check(response, contract=CONTRACT):
    errors = []
    for field, kind in contract.items():
        if field not in response:
            errors.append(f"missing: {field}")
        elif type(response[field]) is not kind:
            errors.append(f"wrong type: {field}")
    return errors

if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "sample.json") as f:
        print(check(json.load(f)) or "Contract OK")
