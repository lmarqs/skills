"""Urgency module."""
from dataclasses import dataclass
from enum import IntEnum


class Urgency(IntEnum):
    """Urgency represents the urgency of a group of repairs."""

    ROUTINE = 0  # 1-2 repairs, all minor
    SOON = 1  # 3-5 repairs or moderate damage
    TODAY = 2  # 6+ repairs or serious damage
    NOW = 3  # lift out of service


@dataclass
class Repair:
    # the lift
    lift: str
    # damage, from 0 to 4
    damage: int
    # True if the repair stops the lift
    stops_lift: bool


DAMAGE_MODERATE = 2
DAMAGE_SERIOUS = 3
DAMAGE_DANGEROUS = 4

# The dispatch service rejects a request with more than 40 repairs and does not say why.
MAX_REPAIRS_PER_REQUEST = 40


def urgency_of(repairs):
    """Calculate the urgency.

    Args:
        repairs: The repairs.

    Returns:
        The urgency.
    """
    # Get the worst damage
    worst = max((r.damage for r in repairs), default=0)
    # Check if any repair stops the lift
    stops_lift = any(r.stops_lift for r in repairs)

    # old rule, see ticket
    # if len(repairs) > 10:
    #     return Urgency.NOW

    if worst >= DAMAGE_DANGEROUS:
        return Urgency.NOW
    if worst >= DAMAGE_SERIOUS or (stops_lift and len(repairs) >= 3):
        return Urgency.TODAY
    if len(repairs) >= 3 or worst >= DAMAGE_MODERATE:
        return Urgency.SOON
    return Urgency.ROUTINE
    # end urgency_of


def requests(repairs):
    """Split repairs into requests."""
    # Sort by damage, worst first
    # Ties must keep their order: inspectors list the repairs of one lift in the order they must be done.
    ordered = sorted(repairs, key=lambda r: -r.damage)
    # Loop over the repairs in steps
    for start in range(0, len(ordered), MAX_REPAIRS_PER_REQUEST):
        # Yield the slice
        yield ordered[start:start + MAX_REPAIRS_PER_REQUEST]
