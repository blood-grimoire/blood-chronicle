<p align="center"><img src="assets/logo.png" alt="Blood Chronicle" width="280"></p>

# Blood Chronicle

**Status:** ✅ CAST — built and verified 2026-12-25
**Stance:** Open — Local. **Capabilities:** the first-party `pkg/http` package's declared set (`Clock`, `Fs`, `Net`, `Process`, `Random`, `Scheduler`) plus this spell's own `Fs` read of the policy file, the `Clock`, and `Stdio`.
**Writing:** the Ledger writing, cast on the Communion chain. Chronicle speaks to COM-03, COM-06, COM-07, and COM-11. No COM gate is marked passed by this chapter; the battery stands 0/12.

The spell reads one page of an account's transaction history (account_tx) from a public node and returns it in a normalized shape with provenance. The spell speaks exactly one method, `account_tx`. **The spell never signs. The spell never submits.** No code path in this spell builds a transaction.

## Protocol

```
$ blood_chronicle fixtures/policy-testnet.txt rDNoXJPZSxzTCpBUv3qN1k8o7Crz1tAFXU
CHRONICLE hash=2BDD79D4D788B5D4F4F35C517517494FE21B8C826D854F60B1D9E6D5B291482F type=OfferCreate account=rx1M3XPrzog4bcyo3ENdgCmDL27r6HZiT result=tesSUCCESS ledger_index=794626 validated=true
CHRONICLE hash=89EEC6CA396E42EB07C6FB2D538B49E8EA6F1DA564C349446894899F0C6014D7 type=OfferCreate account=rx1M3XPrzog4bcyo3ENdgCmDL27r6HZiT result=tesSUCCESS ledger_index=794624 validated=true
# ... 8 further CHRONICLE rows, elided here; the total line counts them
CHRONICLE_TOTAL transactions=10 marker=present
WITNESS node=http://s.altnet.rippletest.net:51234/ ledger_index=795055 retrieved_unix=1798243665 validated=true
```

The full verdict set and the failure modes stand in [SPELL.md](SPELL.md) and in the source header of `main.blood`.

## Proof tier

The headline proof is a **live read**: the cross-check compares the spell's live page for the fixture issuer against a control fetched in the same run, row for row, at two page sizes. account_tx returns the transactions that affected an account, not only the ones it signed: the issuer's page carries the holder's OfferCreates for the issuer's own currency, because an offer for an issued currency touches the issuer's book. The protocol block below shows exactly that, untrimmed in kind.

## Caller

`chronicle.py` is the independent cross-check. It ports the render to Python and runs the Blood binary against the lab double and against the live testnet node with a non-Blood control.

- `python3 chronicle.py check` — every line must read AGREE

## Receipts (2026-12-25)

- `blood check` ok · `blood lint` 0 findings · `blood test` **3 of 3**
- Binary: `blood_chronicle`, 1,857,600 bytes, native ELF
- Lab run: Blood Mock served the recorded fixture (the fixture issuer's real account_tx page, captured 2026-12-25) and the spell rendered it whole
- Live run: the spell read the fixture issuer's history from the live node and matched the control row for row at two page sizes; the node's page floor (a minimum of ten entries on this build) applied to spell and control alike
- Cross-check: `chronicle.py check` — **AGREE** on all 4 cases

## The law

Blood is an early pre-alpha language. Nothing in this org touches keys, payments, or production systems. Every spell declares its reach in its own source, and the compiler enforces the declaration. A manifest describes intent. Only the compiler, the execution environment, and independent tests enforce it.

*Agents bound by Blood.*
