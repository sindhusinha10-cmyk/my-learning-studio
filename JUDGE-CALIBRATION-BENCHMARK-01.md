# JUDGE-CALIBRATION-BENCHMARK-01

Calibration benchmark for Step 3 quality gates: quality_gate.py and book_readiness_v2.py.

Each case lists a name, an input description, the expected result (PASS or FAIL), and the rule checked.

## PASS cases (expected result: PASS)

### PASS-01: clean exam_psc economy chapter
- Input: exam_psc chapter with stakes hook, causal flow, mental model frame, explicit 2024 date, Madhya Pradesh linkage, no banned template tokens, no dashes, labelled fiction block with zero real facts.
- Expected: PASS
- Rule checked: zero-dash, no banned template tokens, active 5 critics, labelled fiction isolation for economy subject.

### PASS-02: clean current_affairs chapter
- Input: current_affairs chapter with explicit March 2024 date, Press Information Bureau primary source, no vague temporal claims, all active critics passing.
- Expected: PASS
- Rule checked: current_affairs dated primary-source readiness, active 5 critics, zero-dash, no banned template tokens.

### PASS-03: clean technical chapter
- Input: technical chapter with syntax-valid Python code snippet, all active critics passing, no banned template tokens, no dashes.
- Expected: PASS
- Rule checked: ast.parse Python syntax verification, active 5 critics, zero-dash, no banned template tokens.

### PASS-04: clean general chapter
- Input: general chapter with over 20 words of coherent narrative, all active critics passing, no banned template tokens, no dashes.
- Expected: PASS
- Rule checked: general narrative readiness (min 20 words), active 5 critics, zero-dash, no banned template tokens.

### PASS-05: clean exam_psc modern-history chapter
- Input: exam_psc modern-history chapter with all active critics passing, no fiction blocks, no banned template tokens, no dashes.
- Expected: PASS
- Rule checked: modern-history 99% real grounded (no fiction allowed), active 5 critics, zero-dash, no banned template tokens.

## FAIL cases (expected result: FAIL)

### FAIL-01: legacy template contamination
- Input: chapter containing a banned legacy template token.
- Expected: FAIL
- Rule checked: LEGACY-QUARANTINE-GATE blocks banned template tokens; NEEDS_CLEAN_REGEN verdict.

### FAIL-02: em-dash forbidden character
- Input: chapter containing U+2014 em-dash character.
- Expected: FAIL
- Rule checked: ZERO-UNICODE-DASH forbids U+2014 em-dash.

### FAIL-03: en-dash forbidden character
- Input: chapter containing U+2013 en-dash character.
- Expected: FAIL
- Rule checked: ZERO-UNICODE-DASH forbids U+2013 en-dash.

### FAIL-04: labelled fiction in modern-history
- Input: exam_psc modern-history chapter containing a labelled fiction block; fiction disallowed in real-grounded history subject.
- Expected: FAIL
- Rule checked: FICTION_DISALLOWED_IN_SUBJECT for modern-history; history must be 99% real grounded.

### FAIL-05: invalid Python code snippet
- Input: technical chapter containing a Python snippet with a syntax error (unterminated string).
- Expected: FAIL
- Rule checked: PYTHON_SYNTAX_ERROR via ast.parse; technical domain requires syntax-valid code.
