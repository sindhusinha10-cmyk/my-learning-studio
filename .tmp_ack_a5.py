import sys, os
sys.path.insert(0, 'tools/coordination')
import coordination
sys.argv = [
    'coordination.py', '--actor', 'chief', 'ack',
    'a5aaff2f9f3740ff82b3431e320058e3',
    '--evidence',
    'ACK: a5aaff2f. R2 finding accepted. '
    'Dedicated route /subject/history/modern returns HTTP 200 and loads /api/modern-history. '
    'Root dashboard (page.tsx) SUBJECTS array correctly shows History progress=0, completedChapters=0, status=active, '
    'parts=[{number:1, name:Modern India Rebuild (MH-01 to MH-20 Step 1 Open), chapters:20}]. '
    'No /showcase route exists; it has not been recommended to Owner. '
    'Webapp F2 fix committed at e92a82d3: chapter 01a corrected from status=completed/progress=100 to '
    'status=legacy-draft/progress=0/acceptance=LEGACY_DRAFT_NOT_ACCEPTED. '
    'Chapters 16 and 17 were already corrected in a prior commit to progress=0, acceptance=LEGACY_DRAFT_NOT_ACCEPTED. '
    'UI readable drilldown (R2-073 gap) is a known open item; commit e92a82d3 is infrastructure repair only. '
    'F1/F3/F4 skeleton repairs also committed at e92a82d3. '
    'Webapp server task-4148 running on port 3000; rebuild not yet run as source changes do not affect standalone build outputs shown in R2 observation. '
    'Owner localhost runtime not certified by this session; claims limited to source code and git evidence.'
]
coordination.main()
