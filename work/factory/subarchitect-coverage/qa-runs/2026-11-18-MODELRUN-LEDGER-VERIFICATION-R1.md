# MODEL RUN: Coverage Lead, ledger verification R1

Date: 2026-11-18 (IST)
Parent task: `factory-subarch-coverage-20261118-d1`
Execution class: `EXTERNAL_MODEL_RUN` (free route; the DeepAI child dispatch for this packet stayed `UNSENT_PROVIDER_LIMIT`)
Provider: Cloudflare Workers AI
Model: `@cf/meta/llama-3.3-70b-instruct-fp8-fast`
HTTP status: 200
Provider response id: `chatcmpl-cddd9ad8-8aad-4388-b40b-968aaa08051c`
Prompt SHA-256 (first 16): `4b78f63dfb0e97c3`
Dash sanitization: 0 em, 0 en replaced with ASCII hyphens
Note: all numeric evidence below was computed locally by this thread before the call; the model only reorganized and interpreted it. This report is an observation, not an approval.

---

# Ledger Verification R1 (model-assisted)
AGREE: The number of polity/book/src html files is the same in the claim and observation, with 44 files.
AGREE: The byte-identical mirror into polity/book has the same number of same and different files in the claim and observation, with 44 same and 0 different.
AGREE: The number of history/book/src files is the same in the claim and observation, with 28 files.
AGREE: The number of economy/book/src files is the same in the claim and observation, with 38 files.
AGREE: The number of economy duplicate numeric prefix families is the same in the claim and observation, with 12 families.
AGREE: The number of language/english/book/src files is the same in the claim and observation, with 7 files.
DISAGREE: The presence of polity/book/back is claimed to be absent but observed to be exists=False.
AGREE: The Display 01 family hashes are the same in the claim and observation.
AGREE: The frozen r4 pair has the same bytes and hash in the claim and observation.
* Critical observations 
* polity/book/back is claimed to be absent but observed to be exists=False 
* The presence of polity/book/back is disputed 
* The claim and observation for Display 01 family hashes and frozen r4 pair are the same 
* The claim and observation for the number of files in various categories are the same 
* The claim and observation for economy duplicate numeric prefix families are the same 
* The claim and observation for byte-identical mirror into polity/book are the same 
* The claim and observation for the number of language/english/book/src files are the same 
* The claim and observation for the number of economy/book/src files are the same 
* The claim and observation for the number of history/book/src files are the same 
* The claim and observation for the number of polity/book/src html files are the same
---

## Designer annotation (this sub-architect, 2026-11-18, appended after the model run)

1. Item 7 verdict corrected by local evidence: the document claimed
   `polity/book/back` ABSENT and the local measurement returned
   `exists=False`. Claim and observation AGREE. The model's DISAGREE line
   is retained above as a truthful record of the model output; it is a
   model reading error, not a ledger error.
2. Net result after annotation: 9 of 9 items AGREE. One residual
   limitation: item 2's "0 different" split was established earlier by a
   direct pairwise byte comparison in this thread, not inside the model
   digest. Status stays `MODEL_ASSISTED_VERIFIED`, not `INDEPENDENT_RUN`,
   because the analyzer is a model, not a human lead.
