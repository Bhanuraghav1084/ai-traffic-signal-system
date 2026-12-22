# AI-Based Adaptive Traffic Signal System

A Smart India Hackathon project idea to make traffic signals smarter using AI-based traffic density detection.

## Problem

Normal traffic signals work on a fixed timer. One side gets green for a fixed time, then the next side, even if there are no vehicles waiting there. Because of this:

- Vehicles wait at red lights even when the crossing road is empty
- Busy roads do not get enough green time
- Traffic jams and fuel wastage increase

## Solution

Integrate AI with traffic signals so green time is decided by real traffic density:

- Detect how many vehicles are waiting on each side using cameras/sensors
- Skip a side completely if it has no vehicles
- Give more green time to the side with more vehicles
- Keep minimum and maximum green time limits so no lane waits forever
- Serve the busiest lane first to smooth traffic flow

## How This Code Works

`traffic_signal_ai.py` simulates the controller logic:

- `Lane` stores the vehicle count of one approach road
- `AdaptiveTrafficController.green_time_for()` calculates green time from vehicle count
- `plan_cycle()` decides the order of green signals for one cycle
- `compare_with_fixed_timer()` compares adaptive timing with a fixed 120-second timer

## Run

```bash
python traffic_signal_ai.py
```

Example output shows the signal plan for a four-way intersection and how much cycle time is saved compared to a fixed timer.

## Tech Stack

- Python
- OOP (classes and dataclasses)
- Traffic density based decision logic

## Future Improvements

- Real vehicle detection using computer vision (OpenCV / YOLO)
- Emergency vehicle priority
- Live dashboard for traffic police / smart city control room
- Integration with Google Maps traffic data

## Author

Bhanu Pratap Raghav  
B.Tech CSE, JECRC University, Jaipur  
Smart India Hackathon Finalist
