def _setup(client):
    ds = client.post("/datasets", json={"name": "qa", "examples": [
        {"input": {"q": "capital of France"}, "expected": "paris", "checks": [{"type": "contains"}]},
        {"input": {"q": "capital of Spain"}, "expected": "Madrid"},
    ]}).json()
    pr = client.post("/prompts", json={"name": "p", "template": "Q: {q}"}).json()
    return ds, pr


def test_eval_flow(client):
    ds, pr = _setup(client)
    assert client.get("/datasets").json()[0]["version"] == 1
    run = client.post("/runs", json={"dataset_id": ds["id"], "prompt_id": pr["id"]}).json()
    assert run["status"] == "completed" and run["summary"]["passed"] == 1 and run["model"] == "gpt-4o-mini"
    failed = client.get(f"/runs/{run['id']}/results", params={"failed_only": True}).json()
    assert len(failed) == 1 and failed[0]["output"] == "Paris"
    assert client.get("/runs").json()[0]["id"] == run["id"]
    cmp = client.get(f"/runs/{run['id']}/compare/{run['id']}").json()
    assert cmp["regressed"] is False


def test_run_by_name_resolves_latest(client):
    _setup(client)
    client.post("/prompts", json={"name": "p", "template": "{q}"})  # v2
    run = client.post("/runs", json={"dataset_id": "qa", "prompt_id": "p"}).json()
    assert client.get(f"/prompts/{run['prompt_id']}").json()["version"] == 2


def test_background_run(client):
    ds, pr = _setup(client)
    run = client.post("/runs", json={"dataset_id": ds["id"], "prompt_id": pr["id"], "background": True}).json()
    assert client.get(f"/runs/{run['id']}").json()["status"] == "completed"  # TestClient drains bg tasks


def test_not_found(client):
    assert client.get("/runs/nope").status_code == 404
    assert client.get("/runs/nope").json() == {"detail": "run 'nope' not found"}
    assert client.post("/runs", json={"dataset_id": "x", "prompt_id": "y"}).status_code == 404
    assert client.get("/health").json() == {"ok": True}
