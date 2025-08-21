# tests/test_model.py
def test_baseline_model_prediction():
    # Mock baseline model returns fixed prediction
    from app import models
    pred = models["baseline"](None)
    assert pred == 0.5

def test_model_a_prediction():
    from app import models
    pred = models["model_a"](None)
    assert pred == 0.7
