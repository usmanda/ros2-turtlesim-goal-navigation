# ROS 2 TurtleSim Goal Navigation

This project implements autonomous goal-based navigation using ROS 2 and TurtleSim.

The turtle continuously calculates distance and orientation error relative to a target coordinate and autonomously navigates toward the goal using proportional control.

## Features

- Autonomous goal navigation
- Distance-based movement
- Orientation correction
- Proportional controller
- Real-time pose feedback
- Goal stopping behavior

## Technologies Used

- ROS 2 Jazzy
- Python
- TurtleSim

## Concepts Learned

- ROS 2 Nodes
- Publishers/Subscribers
- Topics
- Pose and Twist messages
- Feedback control
- Proportional control
- Goal-based navigation
- Robot orientation (theta)
- Euclidean distance
- Angular error control

## Project Structure

```text
turtlesim_goal_ws/
├── src/
│   └── goal_navigation_package/
│       ├── package.xml
│       ├── setup.py
│       ├── setup.cfg
│       └── goal_navigation_package/
│           ├── __init__.py
│           └── goal_navigation_node.py
├── README.md
└── .gitignore


