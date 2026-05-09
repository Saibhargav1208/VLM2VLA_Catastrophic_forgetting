"""
action_verbalizer.py

Converts raw autonomous driving actions (waypoints, speed, steering)
into natural language descriptions for VLM2VLA-AD training.

This is the core novelty of our approach — bridging the distribution gap
between VLM pretraining data and driving fine-tuning data.
"""

from dataclasses import dataclass
from typing import List, Tuple
import math


@dataclass
class DrivingAction:
    """Raw driving action from a dataset like nuScenes."""
    waypoints: List[Tuple[float, float]]  # (x, y) in meters, ego frame
    speed_kmh: float
    steering_rad: float
    horizon_seconds: float = 3.0


class ActionVerbalizer:
    """
    Converts raw driving actions into natural language descriptions.
    
    The goal is to produce text that:
    1. Is faithful to the actual driving maneuver
    2. Stays within the VLM's natural language distribution
    3. Is unambiguous enough to decode back into waypoints
    """

    SPEED_BINS = {
        (0, 5): "nearly stopped",
        (5, 20): "moving slowly",
        (20, 40): "at moderate speed",
        (40, 60): "at highway entry speed",
        (60, 100): "at highway speed",
        (100, float("inf")): "at high speed",
    }

    STEER_BINS = {
        (-float("inf"), -0.15): "turning sharply left",
        (-0.15, -0.05): "steering left",
        (-0.05, 0.05): "going straight",
        (0.05, 0.15): "steering right",
        (0.15, float("inf")): "turning sharply right",
    }

    def verbalize(self, action: DrivingAction) -> str:
        """
        Convert a DrivingAction into a natural language string.
        
        Example output:
        "Drive straight ahead at moderate speed (approximately 35 km/h), 
         maintaining the current lane over the next 3 seconds."
        """
        speed_desc = self._describe_speed(action.speed_kmh)
        steer_desc = self._describe_steering(action.steering_rad)
        lateral_desc = self._describe_lateral_movement(action.waypoints)
        
        description = (
            f"{steer_desc.capitalize()}, {speed_desc} "
            f"(approximately {round(action.speed_kmh / 10) * 10} km/h), "
            f"{lateral_desc} "
            f"over the next {action.horizon_seconds:.0f} seconds."
        )
        return description

    def _describe_speed(self, speed_kmh: float) -> str:
        for (low, high), desc in self.SPEED_BINS.items():
            if low <= speed_kmh < high:
                return desc
        return "at unknown speed"

    def _describe_steering(self, steering_rad: float) -> str:
        for (low, high), desc in self.STEER_BINS.items():
            if low <= steering_rad < high:
                return desc
        return "maintaining direction"

    def _describe_lateral_movement(self, waypoints: List[Tuple[float, float]]) -> str:
        if len(waypoints) < 2:
            return "maintaining current trajectory"
        
        lateral_displacement = waypoints[-1][1] - waypoints[0][1]
        
        if abs(lateral_displacement) < 0.3:
            return "staying in the current lane"
        elif lateral_displacement > 0:
            return "gradually merging to the left"
        else:
            return "gradually merging to the right"


# TODO: Add more sophisticated verbalization
# - Interaction-aware descriptions ("yielding to pedestrian", "following lead vehicle")
# - Temporal structure ("first slow down, then turn left")
# - Uncertainty-aware language for long-tail scenarios
