import tkinter as tk
from tkinter import ttk
import numpy as np
import random
from typing import Tuple
import time

class VirusSimulation:
    # Constants
    GRID_SIZE = 100
    CELL_SIZE = 6
    INITIAL_INFECTED = 0.05  # 5% initial infected
    INFECTION_RATE = 0.75    # 75% chance of infection
    DEATH_RATE = 0.03       # 3% chance of death
    RECOVERY_TIME = 4       # 4 time steps until recovery

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Virus Simulation")
        
        # Initialize grid
        self.grid = np.zeros((self.GRID_SIZE, self.GRID_SIZE), dtype=int)  # 0=healthy, 1=infected, 2=deceased
        self.infection_timer = np.zeros((self.GRID_SIZE, self.GRID_SIZE), dtype=int)
        self.compliance_grid = np.ones((self.GRID_SIZE, self.GRID_SIZE), dtype=bool)
        
        # Statistics
        self.total_deceased = 0
        self.total_infections = 0
        self.new_infections = 0
        
        self.setup_gui()
        self.initialize_infection()
        
    def setup_gui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Canvas for simulation
        self.canvas = tk.Canvas(
            main_frame,
            width=self.GRID_SIZE * self.CELL_SIZE,
            height=self.GRID_SIZE * self.CELL_SIZE,
            bg='white'
        )
        self.canvas.grid(row=0, column=0, columnspan=2)
        
        # Compliance slider
        ttk.Label(main_frame, text="Social Distancing Compliance (%)").grid(row=1, column=0)
        self.compliance_var = tk.DoubleVar(value=50)
        self.compliance_slider = ttk.Scale(
            main_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            variable=self.compliance_var,
            length=200,
            command=self.on_slider_change  # Add callback for slider change
        )
        self.compliance_slider.grid(row=1, column=1)
        
        # Statistics label
        self.stats_label = ttk.Label(main_frame, text="")
        self.stats_label.grid(row=2, column=0, columnspan=2)
        
        # Restart button
        ttk.Button(main_frame, text="Restart Simulation", command=self.restart).grid(row=3, column=0, columnspan=2)
        
    def initialize_infection(self):
        # Reset grid
        self.grid.fill(0)
        self.infection_timer.fill(0)
        
        # Randomly infect 5% of population
        total_cells = self.GRID_SIZE * self.GRID_SIZE
        initial_infected = int(total_cells * self.INITIAL_INFECTED)
        infected_indices = random.sample(range(total_cells), initial_infected)
        
        for idx in infected_indices:
            row = idx // self.GRID_SIZE
            col = idx % self.GRID_SIZE
            self.grid[row, col] = 1
        
        self.total_deceased = 0
        self.total_infections = initial_infected
        self.new_infections = initial_infected
        self.draw()
        self.update_stats()
        
    def on_slider_change(self, value):
        # This function is called whenever the slider value changes
        self.update()
        
    def update(self):
        new_grid = self.grid.copy()
        new_timer = self.infection_timer.copy()
        new_infections = 0
        
        # Update compliance based on slider
        compliance_rate = self.compliance_var.get() / 100
        self.compliance_grid = np.random.random(self.grid.shape) < compliance_rate
        
        for i in range(self.GRID_SIZE):
            for j in range(self.GRID_SIZE):
                if self.grid[i, j] == 1:  # Infected
                    # Update infection timer
                    new_timer[i, j] += 1
                    
                    # Check for recovery or death
                    if new_timer[i, j] >= self.RECOVERY_TIME:
                        if random.random() < self.DEATH_RATE:
                            new_grid[i, j] = 2  # Deceased
                            self.total_deceased += 1
                        else:
                            new_grid[i, j] = 0  # Recovered
                    
                    # Spread infection to neighbors if not complying
                    if not self.compliance_grid[i, j]:
                        for di, dj in [(-1,0), (1,0), (0,-1), (0,1)]:
                            ni, nj = i + di, j + dj
                            if (0 <= ni < self.GRID_SIZE and 
                                0 <= nj < self.GRID_SIZE and 
                                self.grid[ni, nj] == 0):  # Healthy neighbor
                                if (not self.compliance_grid[ni, nj] and 
                                    random.random() < self.INFECTION_RATE):
                                    new_grid[ni, nj] = 1
                                    new_infections += 1
        
        self.grid = new_grid
        self.infection_timer = new_timer
        self.new_infections = new_infections
        self.total_infections += new_infections
        
        self.draw()
        self.update_stats()
        
    def draw(self):
        self.canvas.delete("all")
        for i in range(self.GRID_SIZE):
            for j in range(self.GRID_SIZE):
                x1 = j * self.CELL_SIZE
                y1 = i * self.CELL_SIZE
                x2 = x1 + self.CELL_SIZE
                y2 = y1 + self.CELL_SIZE
                
                # Draw cell
                color = 'green'  # Healthy
                if self.grid[i, j] == 1:
                    color = 'red'   # Infected
                elif self.grid[i, j] == 2:
                    color = 'black' # Deceased
                
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline='')
                
                # Draw non-compliance indicator
                if not self.compliance_grid[i, j] and self.grid[i, j] != 2:
                    self.canvas.create_rectangle(x1, y1, x2, y2, outline='orange')
    
    def update_stats(self):
        stats = f"Total deceased: {self.total_deceased} --- Total infections: {self.total_infections} --- New infections: {self.new_infections}"
        self.stats_label.config(text=stats)
    
    def restart(self):
        self.initialize_infection()
    
    def run(self):
        self.draw()  # Draw initial state
        self.update_stats()  # Show initial stats
        self.root.mainloop()

if __name__ == "__main__":
    simulation = VirusSimulation()
    simulation.run() 