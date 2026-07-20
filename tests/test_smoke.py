from __future__ import annotations

import numpy as np

from cost_conformal.conformal import ConformalPredictor
from cost_conformal.data import OPENML_DATASETS
from cost_conformal.evaluation import CostMatrix, evaluate_prediction_sets


def test_mondrian_prediction_sets_and_metrics() -> None:
    cal_proba = np.array(
        [
            [0.90, 0.10],
            [0.85, 0.15],
            [0.20, 0.80],
            [0.10, 0.90],
        ]
    )
    cal_y = np.array([0, 0, 1, 1])
    test_proba = np.array([[0.70, 0.30], [0.35, 0.65]])
    test_y = np.array([0, 1])

    predictor = ConformalPredictor.fit(cal_proba, cal_y, alpha=0.10, mode="mondrian")
    pred_sets = predictor.predict_sets(test_proba)
    metrics = evaluate_prediction_sets(test_y, pred_sets, CostMatrix())

    assert len(pred_sets) == 2
    assert 0.0 <= metrics["marginal_coverage"] <= 1.0
    assert 0.0 <= metrics["abstention_rate"] <= 1.0


def test_openml_benchmark_registry_has_15_datasets() -> None:
    assert len(OPENML_DATASETS) == 15
    assert "creditcard_2023" not in OPENML_DATASETS
