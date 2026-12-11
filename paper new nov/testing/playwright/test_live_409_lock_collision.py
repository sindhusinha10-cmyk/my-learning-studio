import pytest

SUBJECT_ID = "gate-a-409-subject"

@pytest.mark.live
def test_live_409_lock_collision(api_post):
    first = api_post("/api/subjects", {
        "subject_id": SUBJECT_ID,
        "label": "Gate A 409 subject",
        "description": "temporary subject for lock collision test",
    })
    codes = [first[0]]
    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = [ex.submit(api_post, "/api/subjects", {
            "subject_id": SUBJECT_ID,
            "label": "Gate A 409 subject",
        }) for _ in range(4)]
        for f in futs:
            codes.append(f.result()[0])
    codes = [c for c in codes if c is not None]
    if not codes:
        pytest.skip("subjects endpoint unreachable; cannot exercise 409 conflict")
    assert 409 in codes, "expected a 409 conflict for duplicate subject, got " + str(sorted(set(codes)))
