# Virus Simulation

A Python-based simulation of virus spread in a population, demonstrating the effects of social distancing.

## Features

- Visual grid-based simulation showing virus spread
- Real-time statistics (total deceased, total infections, new infections)
- Adjustable social distancing compliance rate
- Color-coded population status:
  - Green: Healthy
  - Red: Infected
  - Black: Deceased
  - Orange outline: Non-compliant with social distancing

## Requirements

- Python 3.6+
- NumPy
- Tkinter (usually comes with Python)

## Installation

1. Clone this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the simulation:
```bash
python main/virus_simulation.py
```

## Controls

- Use the slider to adjust the percentage of population complying with social distancing
- Click "Restart Simulation" to start a new simulation
- Close the window to exit

## Simulation Parameters

- Initial infected population: 5%
- Infection rate on contact: 75%
- Recovery time: 4 time steps
- Death rate: 3%
- Population grid size: 100x100 