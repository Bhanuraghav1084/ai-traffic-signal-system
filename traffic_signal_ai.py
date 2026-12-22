"""
AI-Based Adaptive Traffic Signal System

Problem:
    Normal traffic signals work on a fixed timer. For example, one side
    gets green for 2 minutes and then the other side gets green for
    2 minutes, even if there are no vehicles waiting on that side.
    This wastes time and increases traffic jams.

Solution:
    Use vehicle count data (from cameras / sensors) and give green
    time according to traffic density. If a lane has no vehicles,
    skip it. If a lane has more vehicles, give it more green time.

This file contains a simple simulation of that idea so the logic can
be tested without real cameras or signal hardware.
"""

from dataclasses import dataclass


@dataclass
class Lane:
    """One approach road at an intersection."""

    name: str
    vehicle_count: int = 0

    @property
    def has_traffic(self) -> bool:
        return self.vehicle_count > 0


class AdaptiveTrafficController:
    """
    Decides green signal time for every lane based on vehicle density.

    Rules:
    - A lane with zero vehicles is skipped (no useless red light wait
      for the other sides).
    - Green time increases with the number of waiting vehicles.
    - Green time is kept between a minimum and maximum limit so that
      no lane waits forever and no lane blocks the junction too long.
    """

    def __init__(self, min_green=10, max_green=60, seconds_per_vehicle=2):
        self.min_green = min_green
        self.max_green = max_green
        self.seconds_per_vehicle = seconds_per_vehicle

    def green_time_for(self, lane: Lane) -> int:
        if not lane.has_traffic:
            return 0
        time_needed = lane.vehicle_count * self.seconds_per_vehicle
        return max(self.min_green, min(self.max_green, time_needed))

    def plan_cycle(self, lanes):
        """
        Return the order in which lanes get green light in one cycle.
        Lanes with more traffic are served first.
        """
        active_lanes = [lane for lane in lanes if lane.has_traffic]
        active_lanes.sort(key=lambda lane: lane.vehicle_count, reverse=True)

        plan = []
        for lane in active_lanes:
            plan.append(
                {
                    "lane": lane.name,
                    "vehicles": lane.vehicle_count,
                    "green_seconds": self.green_time_for(lane),
                }
            )
        return plan

    def compare_with_fixed_timer(self, lanes, fixed_seconds=120):
        """
        Compare total cycle time of a fixed timer system with the
        adaptive system for the same traffic situation.
        """
        fixed_total = len(lanes) * fixed_seconds
        adaptive_total = sum(self.green_time_for(lane) for lane in lanes)
        saved = fixed_total - adaptive_total
        return {
            "fixed_timer_seconds": fixed_total,
            "adaptive_seconds": adaptive_total,
            "time_saved_seconds": saved,
        }


def simulate():
    controller = AdaptiveTrafficController()

    # Example traffic situation at a four-way intersection.
    lanes = [
        Lane("North", vehicle_count=25),
        Lane("South", vehicle_count=8),
        Lane("East", vehicle_count=0),   # no vehicles, will be skipped
        Lane("West", vehicle_count=40),
    ]

    print("Traffic situation:")
    for lane in lanes:
        print(f"  {lane.name}: {lane.vehicle_count} vehicles")

    print("\nAdaptive signal plan for this cycle:")
    for step in controller.plan_cycle(lanes):
        print(
            f"  {step['lane']} -> GREEN for {step['green_seconds']} seconds "
            f"({step['vehicles']} vehicles)"
        )

    comparison = controller.compare_with_fixed_timer(lanes)
    print("\nComparison with fixed timer (120 seconds per side):")
    print(f"  Fixed timer cycle : {comparison['fixed_timer_seconds']} seconds")
    print(f"  Adaptive cycle    : {comparison['adaptive_seconds']} seconds")
    print(f"  Time saved        : {comparison['time_saved_seconds']} seconds")


if __name__ == "__main__":
    simulate()
