#!/usr/bin/env python3
import sys, json, urllib.request, base64, ssl
bmc = "https://bmc-ip/redfish/v1/Chassis/1/Thermal"
user = "root"
pwd = "0penBmc"
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(bmc)
auth = base64.b64encode(f"{user}:{pwd}".encode()).decode()
req.add_header("Authorization", f"Basic {auth}")
with urllib.request.urlopen(req, context=ctx) as r:
    data = json.loads(r.read())
    print(json.dumps(data, ensure_ascii=False, indent=2))
