# Example bridge blueprint: Economy and computer science

Status: worked prototype and initial owner proposals, not an independently reviewed chapter. Ask Auditor 2, the researcher and Chief for corrections and their own three representations. No responses are claimed.

## Learner destination

A learner should distinguish an asset, a ledger and a blockchain; trace a simplified hash link; explain why a hash link alone is not tamper-proof; identify that systems have different validation and consensus mechanisms; and ask appropriate economic questions about uses, risks, incentives and regulation. Avoid investment recommendations and claims about current Indian law until checked against current official sources.

## Prior knowledge and route

1. Economy: what a ledger records and why parties care about authorisation and a consistent history.
2. Computing: data encoding, deterministic hash, collision concept and links. Explain that a hash is not encryption and that hashes do not prove authorship.
3. The toy example: a later record stores an earlier digest, then an edit breaks that link. Show that recomputing the next link makes this toy consistent again, so hash links alone do not create security.
4. Real systems: separately teach signatures, transaction validation, distributed state and the relevant consensus protocol, with actual source-based examples and appropriate limitations. The prototype implements none of these.
5. Economy: distinguish cryptocurrency use, possible non-currency applications, economic tradeoffs, fraud, volatility and regulatory questions. Do not assert an application is safe or useful without a specific case and evidence.

## Three initial representations

| Option | Learner sees | Useful for | Limitation |
|---|---|---|---|
| A: stepwise ledger and SVG | Two fictional transfers, hash link and broken link | First exposure to the local mechanism; the current static prototype demonstrates this. | Not a real protocol or proof of security. |
| B: sourced real-world case | A documented deployment or incident, actors, problem, outcome and independent evidence | Incentives, trust and practical failure modes. | Must select and verify a real case; do not invent a success story. |
| C: executable computing lab | A tiny local hash-link program, learner edits data, observes mismatch and then recomputes the link | Technical cause and limits; existing toy code and tests demonstrate both cases. | It has no signatures, balances, validation, peer network or consensus. |

**Provisional recommendation:** combine A with C for the mechanism, then add B once a trustworthy case has been researched. One author created these proposals, so they are not a three-agent comparison. Independent reviews remain pending.

## Ownership and verification

Auditor 2 coordinates the Economy side under existing permissions. A computing owner has not yet been assigned. The researcher should find accessible authoritative technical and economic sources, flag jurisdiction and current dates, and return exact claim-to-source mappings. The Chief should check the bridge and learning sequence. Each owner edits only its assigned files. Do not treat the toy page as integrated or production-ready.

The `hashlib` library documentation at `https://github.com/python/cpython/blob/3.13/Doc/library/hashlib.rst` provides Python API documentation, not economic evidence or proof that the toy is a secure blockchain. For the next stage independently inspect appropriate primary technical specifications and authoritative economic or regulatory publications; do not pretend they were read here.

## Checks

Run `python3 orchestrator/examples/toy_chain.py` and `PYTHONPATH=orchestrator python3 -m unittest discover -s orchestrator/tests -p 'test_toy_chain.py' -v`. Check that the HTML prints, SVG text remains legible, image alternatives teach the same idea and the user can trace each step. These checks do not establish correctness of later economic claims or completeness of the topic.
