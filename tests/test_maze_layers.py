import pytest

from src.graphql_server import app
from src.maze_generator.schema import MazeSchema


FIELDS = "points solution color seed size layers"


def test_layer_batches_join_like_a_seeded_maze(monkeypatch):
    letters = iter("ABCD")
    monkeypatch.setattr("src.maze_generator.maze.random.choice", lambda choices: next(letters))
    client = app.test_client()

    def batch(after):
        query = "{ getMazeLayers(count: 2, after: %d) { %s } }" % (after, FIELDS)
        response = client.post("/api", json={"query": query})
        assert response.status_code == 200
        return response.get_json()["data"]["getMazeLayers"]

    first = batch(0)
    second = batch(first["layers"])
    assert first["size"] == second["size"] == 2
    assert first["seed"] + second["seed"] == "ABCD"
    assert first["points"][-1] == second["points"][0]
    assert first["solution"][-1] == second["solution"][0]

    whole = MazeSchema.execute('{ getMaze(seed: "ABCD") { %s } }' % FIELDS).data["getMaze"]
    assert second["layers"] == whole["layers"]
    for field in ("points", "solution", "color"):
        assert first[field] + second[field] == whole[field]


def test_layer_batch_defaults_to_one_random_layer():
    result = MazeSchema.execute("{ getMazeLayers { seed size } }")
    assert not result.errors
    batch = result.data["getMazeLayers"]
    assert batch["size"] == 1
    assert batch["seed"] in {"A", "B", "C", "D"}


def test_large_offset_does_not_truncate_a_batch():
    result = MazeSchema.execute("{ getMazeLayers(count: 100, after: 10000) { seed layers } }")
    assert not result.errors
    batch = result.data["getMazeLayers"]
    assert len(batch["seed"]) == 100
    assert 10200 <= batch["layers"] <= 10500


@pytest.mark.parametrize("arguments", ["count: 0", "count: 101", "after: -1", "after: 2147483647"])
def test_invalid_layer_requests(arguments):
    result = MazeSchema.execute("{ getMazeLayers(%s) { seed } }" % arguments)
    assert result.errors
    assert result.data["getMazeLayers"] is None
