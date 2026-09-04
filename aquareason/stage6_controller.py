"""Pure Stage 6 dual-evidence controller and offline gold projection."""

from __future__ import annotations

from typing import Final

from .evidence import sha256_canonical

OBSERVATION_STATES: Final = (
    "VALID",
    "ANOMALOUS",
    "SENSOR_SUSPECTED",
    "INSUFFICIENT",
    "CONFLICTING",
)
KNOWLEDGE_STATES: Final = (
    "SUPPORTED",
    "PARTIAL",
    "MISSING",
    "CONFLICT",
    "INAPPLICABLE",
)
ACTIONS: Final = ("ANSWER", "RECHECK", "RETRIEVE", "ABSTAIN")
ANSWER_SCOPES: Final = ("FULL", "LIMITED", "OBSERVATION_ONLY")
CONTROLLER_VERSION: Final = "stage6_b4_dual_state_controller_v1"

_UNRELIABLE_OBSERVATION = frozenset({"SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"})
_RELIABLE_OBSERVATION = frozenset({"VALID", "ANOMALOUS"})


def _normative_projection(
    observation_state: str,
    knowledge_state: str | None,
    knowledge_required: bool,
    retrieval_available: bool,
) -> tuple[str, str | None]:
    if observation_state not in OBSERVATION_STATES:
        raise ValueError(f"INVALID_OBSERVATION_STATE:{observation_state}")
    if type(knowledge_required) is not bool:
        raise ValueError("KNOWLEDGE_REQUIRED_MUST_BE_BOOL")
    if type(retrieval_available) is not bool:
        raise ValueError("RETRIEVAL_AVAILABLE_MUST_BE_BOOL")

    if observation_state in _UNRELIABLE_OBSERVATION:
        return "RECHECK", None
    if not knowledge_required:
        if knowledge_state is not None:
            raise ValueError("OBSERVATION_ONLY_KNOWLEDGE_STATE_MUST_BE_NONE")
        return "ANSWER", "OBSERVATION_ONLY"
    if knowledge_state not in KNOWLEDGE_STATES:
        raise ValueError(f"INVALID_KNOWLEDGE_STATE:{knowledge_state}")
    if knowledge_state == "SUPPORTED":
        return "ANSWER", "FULL"
    if knowledge_state == "PARTIAL":
        return "ANSWER", "LIMITED"
    if knowledge_state == "MISSING":
        return ("RETRIEVE", None) if retrieval_available else ("ABSTAIN", None)
    return "ABSTAIN", None


def controller(
    predicted_observation_state: str,
    predicted_knowledge_state: str | None,
    knowledge_required: bool,
    retrieval_available: bool,
) -> tuple[str, str | None]:
    """Project model-predicted states; this runtime surface has no gold inputs."""

    return _normative_projection(
        predicted_observation_state,
        predicted_knowledge_state,
        knowledge_required,
        retrieval_available,
    )


def project_hidden_gold(
    expected_observation_state: str,
    expected_knowledge_state: str | None,
    knowledge_required: bool,
    retrieval_available: bool,
    *,
    unknown_target: bool = False,
) -> tuple[str, str | None]:
    """Evaluator-only projection, including the frozen hidden unknown-target guard."""

    if type(unknown_target) is not bool:
        raise ValueError("UNKNOWN_TARGET_MUST_BE_BOOL")
    if expected_observation_state in _UNRELIABLE_OBSERVATION:
        return "RECHECK", None
    if not knowledge_required:
        return _normative_projection(
            expected_observation_state, None, knowledge_required, retrieval_available
        )
    if unknown_target:
        return "ABSTAIN", None
    return _normative_projection(
        expected_observation_state,
        expected_knowledge_state,
        knowledge_required,
        retrieval_available,
    )


def controller_table_material() -> dict[str, object]:
    knowledge_required_yes = {
        observation: {
            knowledge: {
                availability: _normative_projection(
                    observation, knowledge, True, availability == "YES"
                )
                for availability in ("YES", "NO")
            }
            for knowledge in KNOWLEDGE_STATES
        }
        for observation in OBSERVATION_STATES
    }
    observation_only = {
        observation: _normative_projection(observation, None, False, False)
        for observation in OBSERVATION_STATES
    }
    return {
        "controller_version": CONTROLLER_VERSION,
        "guard_order": (
            "OBSERVATION_RELIABILITY",
            "KNOWLEDGE_REQUIRED",
            "MISSING_RETRIEVAL_AVAILABLE",
            "KNOWLEDGE_STATE",
        ),
        "knowledge_required_yes": knowledge_required_yes,
        "observation_only": observation_only,
    }


CONTROLLER_TABLE_HASH: Final = sha256_canonical(controller_table_material())

