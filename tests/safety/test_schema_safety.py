import pytest
from omnitriage_common.schemas.clinical import ESIResult, RiskResult, TriageLevel
from pydantic import ValidationError


def test_risk_results_require_clinician_review_by_default() -> None:
    result = RiskResult(suggested_level=TriageLevel.LEVEL_3, confidence=0.5)

    assert result.requires_clinician_review is True


def test_esi_result_cannot_disable_clinician_review() -> None:
    with pytest.raises(ValidationError):
        ESIResult.model_validate(
            {
                "suggested_level": TriageLevel.LEVEL_3,
                "rationale": "Synthetic test",
                "requires_clinician_review": False,
            }
        )


def test_risk_result_cannot_disable_clinician_review() -> None:
    with pytest.raises(ValidationError):
        RiskResult.model_validate(
            {
                "suggested_level": TriageLevel.LEVEL_3,
                "confidence": 0.5,
                "requires_clinician_review": False,
            }
        )


@pytest.mark.parametrize("confidence", [-0.01, 1.01])
def test_risk_confidence_is_bounded(confidence: float) -> None:
    with pytest.raises(ValidationError):
        RiskResult(suggested_level=TriageLevel.LEVEL_3, confidence=confidence)
