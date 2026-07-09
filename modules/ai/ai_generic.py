"""Implements AI for 2d game."""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from modules.team import Team


@dataclass(kw_only=True)
class _AiGeneric:
    """Manages autonomous decision-making: production, building, scouting, attacking.

    Supports personalities for varied behavior.
    """

    # init:
    preferred_build_direction: float
    """Preferred build direction angle."""
    allies: frozenset[Team]

    # internal:
    timer_offset = random.randint(0, 180)  # Stagger starts by up to 3 seconds (at 60 FPS)
    interval_multiplier = random.uniform(0.7, 1.3)  # Vary speeds: 70-130% of base intervals
    personality: Literal["AGGRESSIVE", "DEFENSIVE", "BALANCED", "RUSHER"] = random.choice(
        ["AGGRESSIVE", "DEFENSIVE", "BALANCED", "RUSHER"]
    )  # Random trait
    action_timer: int = field(init=False, default=0)
    defense_timer: int = field(init=False, default=0)
    scout_timer: int = field(init=False, default=0)
    attack_timer: int = field(init=False, default=0)
    build_jitter = random.uniform(0.1, 0.5)  # Extra randomness in build angles (lower = more biased)
    threat_level: float = field(init=False, default=0)
    military_strength: int = field(init=False, default=0)
    enemy_strength: int = field(init=False, default=0)
    economy_level: int = field(init=False, default=0)
    barracks_index: int = field(init=False, default=0)
    warfactory_index: int = field(init=False, default=0)
    hangar_index: int = field(init=False, default=0)

    @property
    def aggression_bias(self) -> float:
        return 1.2 if self.personality in ["AGGRESSIVE", "RUSHER"] else 0.8 if self.personality == "DEFENSIVE" else 1.0
