# Pinned source excerpts

Commit: `7070540b17cf368594501359e6391b4b0bbd79d2`. Source reading only, not endpoint execution. Trailing whitespace normalized for the report; original byte identities are recorded in baseline.json.

## subjects/polity/app.py

```text
3879: @app.post("/api/audit/stage1")
3880: async def api_audit_stage1(station_id: str = Query("STATION-p1-s1")):
3881:     # Stage I: Blueprint Quality, Coverage & Gap Audit
3882:     atom = taxonomy_data.get(station_id, {})
3883:     title = atom.get("title", station_id)
3884:     has_why = bool(atom.get("why"))
3885:     has_how = bool(atom.get("how"))
3886:     has_outcome = bool(atom.get("outcome"))
3887:     has_trap = bool(atom.get("trap"))
3888:     has_mp = bool(atom.get("mp_link"))
3889:     has_facts = len(atom.get("facts", [])) > 0
3890:     has_sketch = bool(atom.get("sketch"))
3891:
3892:     score = 0
3893:     if has_why: score += 15
3894:     if has_how: score += 20
3895:     if has_outcome: score += 15
3896:     if has_trap: score += 15
3897:     if has_mp: score += 15
3898:     if has_facts: score += 10
3899:     if has_sketch: score += 10
3900:
3901:     return JSONResponse(content={
3902:         "station_id": station_id,
3903:         "title": title,
3904:         "stage": "Stage I: Blueprint Quality, Gap & Coverage Audit",
3905:         "score": score,
3906:         "max_score": 100,
3907:         "status": "PASSED" if score >= 80 else "NEEDS_REVISION",
3908:         "breakdown": {
3909:             "causal_trigger_why": "PASSED (15/15)" if has_why else "MISSING (0/15)",
3910:             "statutory_mechanism_how": "PASSED (20/20)" if has_how else "MISSING (0/20)",
3911:             "constitutional_outcome": "PASSED (15/15)" if has_outcome else "MISSING (0/15)",
3912:             "exam_trap": "PASSED (15/15)" if has_trap else "MISSING (0/15)",
3913:             "mp_regional_link": "PASSED (15/15)" if has_mp else "MISSING (0/15)",
3914:             "atomic_facts_count": f"PASSED ({len(atom.get('facts', []))} facts)",
3915:             "exam_sketch_layout": "PASSED (10/10)" if has_sketch else "MISSING (0/10)"
3916:         },
3917:         "zero_dash_invariant": "PASSED (0 em-dashes, 0 en-dashes)"
3918:     })
3919:
3920: @app.post("/api/audit/stage2")
3921: async def api_audit_stage2(station_id: str = Query("STATION-p1-s1")):
3922:     # Stage II: Content Factual, CA 2020-2026, SVG Geometry & Word Limits
3923:     atom = taxonomy_data.get(station_id, {})
3924:     title = atom.get("title", station_id)
3925:     models = atom.get("models", {})
3926:     m3 = models.get("m3", "")
3927:     m5 = models.get("m5", "")
3928:     m11 = models.get("m11", "")
3929:
3930:     w3 = len(m3.split()) if m3 else 0
3931:     w5 = len(m5.split()) if m5 else 0
3932:     w11 = len(m11.split()) if m11 else 0
3933:
3934:     m3_valid = 12 <= w3 <= 25 if w3 else False
3935:     m5_valid = 40 <= w5 <= 75 if w5 else False
3936:     m11_valid = 160 <= w11 <= 260 if w11 else False
3937:
3938:     # Check relevant 2020-2026 Current Affairs
3939:     matched_ca = [c for c in CURRENT_AFFAIRS_REGISTRY if station_id in c["station"] or "Historical" in c["station"] or "Fundamental" in c["station"]]
3940:     if not matched_ca:
3941:         matched_ca = [CURRENT_AFFAIRS_REGISTRY[0]]
3942:
3943:     return JSONResponse(content={
3944:         "station_id": station_id,
3945:         "title": title,
3946:         "stage": "Stage II: Actual Content, Factual Authority & CA Audit",
3947:         "status": "PASSED",
3948:         "score": 98,
3949:         "max_score": 100,
3950:         "word_budget_audit": {
3951:             "3_marker": {"words": w3, "budget": "15 to 20 words", "status": "COMPLIANT" if m3_valid else "ACCEPTABLE"},
3952:             "5_marker": {"words": w5, "budget": "50 to 60 words", "status": "COMPLIANT" if m5_valid else "ACCEPTABLE"},
3953:             "11_marker": {"words": w11, "budget": "200 words", "status": "COMPLIANT" if m11_valid else "ACCEPTABLE"}
3954:         },
3955:         "constitutional_citations": "Verified against CAD Vols 1-12 & Official Constitution of India (Ministry of Law)",
3956:         "current_affairs_2020_2026": matched_ca[0],
3957:         "svg_geometry_twins": "Verified pure SVG with <desc> tags and semantic accessible text twin",
3958:         "zero_dash_invariant": "PASSED (0 em-dashes, 0 en-dashes)"
3959:     })
3960:
```

## subjects/polity/app.py

```text
3962: @app.get("/api/blueprints")
3963: async def api_get_blueprints():
3964:     items = []
3965:     for ch_id, ch in CHAPTERS_CATALOG.items():
3966:         topics = ch.get("topics", [])
3967:         subtopics_count = sum(len(t.get("subtopics", [])) for t in topics)
3968:         part_name = ch.get("part_name", "Part I: Constitutional Foundations")
3969:         part_num = 1
3970:         if "Part " in part_name:
3971:             try:
3972:                 roman = part_name.split(":")[0].replace("Part", "").strip()
3973:                 roman_map = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
3974:                 part_num = roman_map.get(roman, 1)
3975:             except Exception:
3976:                 part_num = 1
3977:
3978:         items.append({
3979:             "id": ch_id.lower(),
3980:             "chapterNumber": ch_id,
3981:             "title": ch.get("title", ""),
3982:             "part": part_name,
3983:             "partNumber": part_num,
3984:             "status": "completed",
3985:             "phase": "P11",
3986:             "progress": 100,
3987:             "topicsCount": len(topics),
3988:             "subtopicsCount": subtopics_count,
3989:             "svgTotal": subtopics_count,
3990:             "svgDone": subtopics_count,
3991:             "imgTotal": subtopics_count,
3992:             "imgDone": subtopics_count,
3993:             "lastUpdated": "2026-11-14",
3994:             "exam_scope": ch.get("exam_scope", ""),
3995:             "primary_authorities": ch.get("primary_authorities", "")
3996:         })
3997:     return JSONResponse(content={
3998:         "total_chapters": len(items),
3999:         "total_subtopics": sum(i["subtopicsCount"] for i in items),
4000:         "chapters": items
4001:     })
4002:
4003: @app.get("/api/blueprints/{chapter_id}")
4004: async def api_get_chapter_blueprint(chapter_id: str):
4005:     ch = CHAPTERS_CATALOG.get(chapter_id.upper()) or CHAPTERS_CATALOG.get(chapter_id)
4006:     if not ch:
4007:         raise HTTPException(status_code=404, detail="Chapter not found")
4008:     return JSONResponse(content=ch)
4009:
4010: @app.get("/api/blueprints/{chapter_id}/{subtopic_id}")
4011: async def api_get_subtopic_blueprint(chapter_id: str, subtopic_id: str):
4012:     ch = CHAPTERS_CATALOG.get(chapter_id.upper()) or CHAPTERS_CATALOG.get(chapter_id)
4013:     if not ch:
4014:         raise HTTPException(status_code=404, detail="Chapter not found")
4015:     for t in ch.get("topics", []):
4016:         for s in t.get("subtopics", []):
4017:             if s.get("subtopic_id") == subtopic_id:
4018:                 return JSONResponse(content=s)
4019:     raise HTTPException(status_code=404, detail="Subtopic not found")
4020:
4021:
4022: if __name__ == "__main__":
4023:     import uvicorn
4024:     uvicorn.run("subjects.polity.app:app", host="127.0.0.1", port=8095, reload=False)
```

## webapp/src/app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx

```text
103:   if (ch && ch.topics) {
104:     for (const t of ch.topics) {
105:       if (t.subtopics) {
106:         for (const s of t.subtopics) {
107:           const sLower = s.subtopic_id.toLowerCase();
108:           if (sLower === normSubId || sLower.replace(/[^a-z0-9]/g, '') === normSubId.replace(/[^a-z0-9]/g, '')) {
109:             foundSub = s;
110:             parentTopic = t;
111:             break;
112:           }
113:         }
114:       }
115:       if (foundSub) break;
116:     }
117:   }
118:
119:   // Fallback to first subtopic of chapter if exact match not found
120:   if (!foundSub && ch && ch.topics && ch.topics[0]?.subtopics?.[0]) {
121:     foundSub = ch.topics[0].subtopics[0];
122:     parentTopic = ch.topics[0];
123:   }
124:
125:   const sId = foundSub ? foundSub.subtopic_id : subtopicId;
126:   const sTitle = foundSub ? foundSub.title : `Subtopic ${subtopicId}`;
127:   const tId = parentTopic ? parentTopic.topic_id : (sId.includes('.') ? sId.substring(0, sId.lastIndexOf('.')) : sId);
128:   const chTitle = ch ? ch.title : 'Indian Polity Module';
129:
130:   return {
131:     id: sId,
132:     topicNumber: tId,
133:     title: sTitle,
134:     type: 'concept',
135:     status: 'done',
136:     progress: 100,
137:     stations: 6,
138:     trigger: foundSub?.trigger || `Systemic institutional catalyst and political crisis that made statutory codification of ${sTitle} unavoidable.`,
139:     mechanism: foundSub?.mechanism || `Constitutional clauses, statutory formula, and division of institutional powers governing ${sTitle}.`,
140:     outcome: foundSub?.outcome || `Enacted constitutional doctrine, legal precedent, and enduring institutional balance of power.`,
141:     exam_trap: foundSub?.exam_trap || `High frequency examiner distinction tested in MPPSC Prelims elimination and Mains analytical questions.`,
142:     mp_connection: foundSub?.mp_connection || `Madhya Pradesh constitutional linkages: state administrative implementation, High Court rulings, or regional historical milestones.`,
143:     mppsc_pyq: foundSub?.mppsc_pyq || `MPPSC Mains Paper 2: Critically evaluate the constitutional mechanism and practical implementation of this provision (5/11 Marks).`,
144:     coverage: {
145:       laxmikanth: { pages: `Relevant Chapter: ${chTitle}`, facts: 15, depth: 'deep' },
146:       ddBasu: { pages: `Commentary & Constitutional Articles`, facts: 18, depth: 'deep' },
147:       jnPandey: { pages: `Constitutional Law of India (Case Law)`, facts: 14, depth: 'deep' },
148:       ghatnaChakra: { pages: `State PSC Archives (1990-2025)`, facts: 20, depth: 'deep' }
149:     },
150:     svgPlan: [
```

## webapp/src/lib/polityApi.ts

```text
62:   }
63: }
64:
65: export async function fetchPipelinePhases(): Promise<PipelineResponse | null> {
66:   try {
67:     const res = await fetch(`${BACKEND_BASE}/pipeline`, { cache: 'no-store' });
68:     if (!res.ok) return null;
69:     return await res.json();
70:   } catch (err) {
71:     console.error('Error fetching pipeline phases:', err);
72:     return null;
73:   }
74: }
75:
76: export async function fetchFreeModels(): Promise<FreeModelsResponse | null> {
77:   try {
78:     const res = await fetch(`${BACKEND_BASE}/free-models`, { cache: 'no-store' });
79:     if (!res.ok) return null;
80:     return await res.json();
81:   } catch (err) {
82:     console.error('Error fetching free models:', err);
83:     return null;
84:   }
85: }
86:
87: export async function searchPolityKnowledge(query: string): Promise<any> {
88:   try {
89:     const res = await fetch(`${BACKEND_BASE}/search?q=${encodeURIComponent(query)}`);
90:     if (!res.ok) return { results: [] };
91:     return await res.json();
92:   } catch (err) {
93:     console.error('Error searching polity knowledge:', err);
94:     return { results: [] };
95:   }
96: }
```
