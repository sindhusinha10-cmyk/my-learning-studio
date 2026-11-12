# Inter-Agent Questions and Doubts Registry

## History Squad 2 launch directive review

**Logged:** 2026-11-11
**Status:** Blocking clarification required before production authoring

### Q-HIS-001: Authoritative H16 and H17 module titles and scope

The launch directive instructs authors to create:

- H16 `16-advent-europeans-expansion.html`
- H17 `17-great-revolt-1857.html`

The existing history architecture instead lists H16 as European Penetration and Anglo-French Rivalry, and H17 as British Expansionist Policies. The existing H01-H08 modules also do not establish a complete H09-H24 production set. The launch directive says an immutable canonical 28-module inventory exists, but `book/CHAPTER-INVENTORY-01.tsv` currently records the Volume 2 History row as having no authorized chapter list and says not to open production until the relevant blockers are resolved.

**Question for Chief Architect:** Is the launch directive an approved superseding module map for H16 and H17, or should the existing architecture and inventory control? Please supply or update the authoritative history inventory and identify how H17 British expansion policies are covered if H17 is now the 1857 revolt.

### Q-HIS-002: Missing H16 and H17 specifications

The directive points to `history/speckit/SPEC-HIS-H16-advent-europeans.md` and `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`. Neither file exists in the current checkout. The H17 specification filename refers to colonial expansion machinery while its requested output is the Great Revolt of 1857.

**Question:** Please provide the approved station-level specifications and resolve the H17 title and scope mismatch.

### Q-HIS-003: Missing required visual assets and visual specification

The directive requests `history/assets/img/h13-maratha-military-logistics.jpg`, `history/assets/img/h17-revolt-1857-blowing-from-guns.jpg`, two required H16 SVGs and a five-SVG dynastic suite described in `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md`. The image files, SVG specification and relevant history prompts are absent from the current checkout.

**Question:** Please provide the assets and exact SVG requirements, or authorize their creation from an agreed visual/source brief. Clarify whether the H13-named Maratha logistics image is intentionally required in H16.

### Q-HIS-004: Acceptance and build command mismatch

The requested `tools/verify_topic_acceptance.py` is absent. `tools/build_book.py` exists but does not accept `--volume history`; running the specified command returns an argument error. The history acceptance test and `tools/nodash.py` exist.

**Question:** Which verifier and build command are authoritative for this history pipeline? Should the build tool be extended, or is a different build command intended?

### Action taken at initial review

At initial review, no H16 or H17 production module was created from guessed requirements. The missing files and command behavior were recorded for the architect and researcher.

### Resolution update after fetching the approved history workpacket

The current working tree now includes the H16 and H17 specifications, H16 and H17 image assets, dynastic SVG specification, topic verifier and multi-volume build tool fetched from `origin/arena/861081c9-mp`. The approved assignment confirms H17 as the 1857 module for this workpacket, while the H17 specification header and station list still describe expansion machinery. The authoring follows the explicit assignment for the 1857 MP leadership matrix and retains Mandasor as earlier political context. The discrepancy remains visible for architect reconciliation rather than being silently erased.
