import sys
from pathlib import Path

# Ensure repo root is on sys.path so `server` package imports resolve during tests
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server.app.services.predictive_service import predict


def test_predict_fast_attack():
    env = {"temperature": 20.0, "humidity": 30.0, "surface": "turf"}
    out = predict(env)
    assert out["recommended_style"] == "fast-attack"


def test_predict_controlled():
    env = {"temperature": 12.0, "humidity": 65.0, "surface": "grass"}
    out = predict(env)
    assert out["recommended_style"] == "controlled-possession"
