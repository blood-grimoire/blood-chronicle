#!/usr/bin/env python3
"""Independent cross-check for Blood Chronicle.

A second implementation in Python of the render. It runs the
Blood binary against the court's Blood Mock (the recorded
fixture), against a denying policy, and against the live XRPL
testnet node with a control this script fetches itself. The
target account is the fixture issuer, whose history is closed,
so the live page must match the control exactly, row for row.

Usage: python3 chronicle.py check
Every line must read AGREE.
"""

import json
import os
import subprocess
import sys
import time
import urllib.request

for _k in list(os.environ):
    if "proxy" in _k.lower():
        del os.environ[_k]
os.environ["NO_PROXY"] = "*"

HERE = os.path.dirname(os.path.abspath(__file__))
MOCK = os.path.join(HERE, "..", "blood-mock", "blood_mock")
SPELL = os.path.join(HERE, "blood_chronicle")
PORT = 8916
NODE = "http://s.altnet.rippletest.net:51234/"
ISSUER = "rDNoXJPZSxzTCpBUv3qN1k8o7Crz1tAFXU"


def chronicle_lines(result):
    out = []
    for e in result["transactions"]:
        out.append(
            f"CHRONICLE hash={e['tx']['hash']} type={e['tx']['TransactionType']} "
            f"account={e['tx']['Account']} result={e['meta']['TransactionResult']} "
            f"ledger_index={e['tx']['ledger_index']} "
            f"validated={str(e['validated']).lower()}")
    marker = "present" if result.get("marker") else "absent"
    out.append(f"CHRONICLE_TOTAL transactions={len(result['transactions'])} marker={marker}")
    return out


def rpc(body_obj, url=NODE):
    req = urllib.request.Request(url, data=json.dumps(body_obj).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def history(account, limit=10):
    return rpc({"method": "account_tx",
                "params": [{"account": account, "limit": limit}]})["result"]


def run_spell(args):
    return subprocess.run([SPELL] + args, capture_output=True, text=True, timeout=90)


def report(name, ok, detail=""):
    print(f"{'AGREE' if ok else 'DISAGREE'} {name}")
    if not ok and detail:
        print(f"  {detail}")
    return ok


def main():
    if len(sys.argv) != 2 or sys.argv[1] != "check":
        print("usage: python3 chronicle.py check")
        return 2
    results = []
    recorded = json.load(open(os.path.join(HERE, "fixtures", "recorded-account-tx.json")))
    want = chronicle_lines(recorded["result"])

    server = subprocess.Popen([MOCK, os.path.join(HERE, "fixtures", "mock-account-tx.json"), str(PORT)],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    try:
        line = server.stdout.readline().strip()
        assert line == f"MOCK listening on 127.0.0.1:{PORT} fixtures=1", line
        time.sleep(0.2)
        lab_url = f"http://127.0.0.1:{PORT}/"
        proc = run_spell(["fixtures/policy-lab.txt", ISSUER, "10", lab_url])
        lines = proc.stdout.splitlines()
        ok = proc.returncode == 0 and lines[:-1] == want
        results.append(report("lab fixture chronicle", ok, f"stdout={proc.stdout!r}"))
        proc = run_spell(["fixtures/policy-deny.txt", ISSUER, "10", lab_url])
        results.append(report("deny before wire",
                              proc.stdout == f"DENY rule=cleartext_http url={lab_url}\n"
                              and proc.returncode == 1,
                              f"exit={proc.returncode} stdout={proc.stdout!r}"))
    finally:
        server.kill()

    control = history(ISSUER)
    proc = run_spell(["fixtures/policy-testnet.txt", ISSUER])
    lines = proc.stdout.splitlines()
    ok = proc.returncode == 0 and lines[:-1] == chronicle_lines(control)
    results.append(report("live testnet chronicle", ok, f"stdout={proc.stdout!r}"))

    control = history(ISSUER, 3)
    proc = run_spell(["fixtures/policy-testnet.txt", ISSUER, "3"])
    lines = proc.stdout.splitlines()
    ok = proc.returncode == 0 and lines[:-1] == chronicle_lines(control)
    results.append(report("live page at a second limit", ok, f"stdout={proc.stdout!r}"))

    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
