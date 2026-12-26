# Blood Chronicle — the spell

**Status:** Cast

## Purpose

The spell reads one page of an account's transaction history (account_tx) from a public node and returns it in a normalized shape with provenance. The spell speaks exactly one method: `account_tx`. The methods change nothing on any ledger. The spell stands on the Communion chain: Blood Gate's policy judges the node, the policy configures the transport, and `pkg/http` carries the read that rides POST.

## The law of this spell

Chronicle never signs. Chronicle never submits. The spell holds no keys. The spell's requests are reads, and reads are all the spell can express: no code path in this spell builds a transaction, a signature, or a submission.

## Stance

- **Stance:** Open — Local.
- **Declared capabilities:** the first-party `pkg/http` package declares Clock, Fs, Net, Process, Random, and Scheduler. This spell's own source adds an Fs read of the policy file, the Clock for the witness line, and Stdio. The declared set is wide because the package's set is wide. The fact is reported, not hidden.
- **Enforced restriction:** three mechanisms bind this spell, and each is named. The Gate judgement runs before the request is built, and a DENY ends the run with no wire contact. The parsed policy becomes the `ClientFetchConfig`, so judge and client read the same document in the same run. The response limit is enforced by `pkg/http` while the body arrives.
- **Stated plainly:** the spell reads only the policy file named in its first argument and queries only the node the policy admits. Those are disciplines of this spell's code. The capability grant itself is the wide one above, and no narrower grant is claimed.

## Protocol

Usage: `blood_chronicle <policy-file> <account> [limit] [node-url]`. The node defaults to `http://s.altnet.rippletest.net:51234/`, a public XRPL testnet node in its plain-HTTP form. The verdict set stands in the source header of `main.blood`, and the protocol block in README.md shows a real run.

- Exit 0 on a rendered result.
- Exit 1 on a Gate denial, a node error, or a transport failure.
- Exit 2 on a shape, policy, or usage error, before any wire contact.

## The rendering

- The result word renders as the ledger's own: tesSUCCESS, tecDUPLICATE, and their kin stand verbatim, failures included. A failed transaction is history too, and this spell does not tidy it away.
- One page per run. The response carries a marker when more pages stand, and the spell reports the marker's presence on its total line. This method's marker is an object ({ledger, seq}), not a string; the spell models it as one.
- The witness ledger_index is the response's ledger_index_max, the newest ledger the page reaches.
- account_tx returns the transactions that affected an account, not only the ones it signed. An issuer's page carries other accounts' offers for its currency. The spell renders what the method returns; the chapter names the semantics so no reader mistakes the page for a signing log.

## Limits

One page per run. The page size is 1 to 200, default 10. The response limit is 1,048,576 bytes: transaction metadata is bulky, and the cap stands declared here and in spell.yaml. The response limit is 1048576 bytes at the wire. The request timeout is 20 seconds. Plain HTTP only: `pkg/tls` stays unaudited and unused.

## Failure modes

- A denied node earns no wire contact.
- A malformed argument earns no wire contact and no policy judgement.
- A node error renders in the node's own word. The spell never invents a friendlier one.
- An undecodable reply earns `bad_response`. The spell never renders a partial result as if it were whole.

## Proof tier

The headline proof is a **live read**: the cross-check compares the spell's live page for the fixture issuer against a control fetched in the same run, row for row, at two page sizes. account_tx returns the transactions that affected an account, not only the ones it signed: the issuer's page carries the holder's OfferCreates for the issuer's own currency, because an offer for an issued currency touches the issuer's book. The protocol block below shows exactly that, untrimmed in kind.

## Communion battery

This spell speaks to COM-03 (destination policy), COM-06 (resource limits), COM-07 (response validation), and COM-11 (execution evidence). This chapter marks no COM gate passed. The battery stands 0/12 until a dedicated qualification run.
