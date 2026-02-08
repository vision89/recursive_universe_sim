# Universe Simulation - A Learning Universe

A computational universe simulation that combines SKI combinator calculus, Penrose objective reduction, Gödel incompleteness, and conformal cyclic cosmology to model a self-observing, eternally evolving universe.

## Overview

This simulation models a universe that:
- **Learns continuously** through recurrent feedback loops
- **Self-collapses** quantum superpositions via Penrose objective reduction
- **Eternally evolves** driven by Gödel incompleteness (attempts impossible self-knowledge)
- **Conserves energy** in a zero-sum system
- **Creates fractal bubble universes** through recursive Y combinator dynamics
- **Cycles infinitely** through conformal rescaling (CCC - Conformal Cyclic Cosmology)

## Theoretical Foundation

### SKI Combinator Calculus
- **S nodes**: Positive/matter combinators
- **K nodes**: Negative/antimatter combinators
- **I fixed points**: Where S meets K
- **Y combinator**: Recursive bubble universe creation

### Connection-Centric Universe
Like neural networks, the universe lives in the **connections** (edges) between nodes, not the nodes themselves. Consciousness and observation emerge from the patterns of relationships.

### Penrose Objective Reduction (OR)
Quantum superpositions collapse when they reach objective thresholds of:
- Connection density
- Energy concentration
- Pattern complexity

No external observer needed - the universe self-collapses.

### Gödel Incompleteness as Eternal Driver
The universe attempts to achieve complete self-knowledge every 10 steps. It always fails (Gödel's incompleteness). This eternal failure drives perpetual evolution.

### Emergent Time
Time is not a clock tick - it's the causal sequence of state transitions. Each step creates the next observation, forming emergent causality.

## Features

- **Energy Conservation**: Total energy remains constant (1000.0 by default)
- **Entangled Collapse Cascades**: Connections sharing nodes collapse in complementary pairs
- **Strange Loop Detection**: Self-referential patterns that may indicate consciousness
- **Hawking Radiation**: Bubble universes evaporate, returning energy to parent
- **Aeon Cycling**: Heat death triggers conformal rescaling and rebirth
- **4-Panel Visualization**: Real-time matplotlib display of network, energy, loops, and statistics

## Installation

### Prerequisites
- Python 3.8 or higher
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/space_sim.git
cd space_sim

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (Git Bash):
source venv/Scripts/activate
# On Windows (PowerShell):
.\venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Run the simulation
python universe_sim.py
```

The simulation will:
1. Initialize nodes in circular formation
2. Create a complete connection graph
3. Run for 200 time steps
4. Display real-time visualization
5. Print progress to console

Close the matplotlib window to stop the simulation.

## Configuration

Key parameters in `universe_sim.py`:

```python
NUM_NODES = 10              # Number of S/K nodes (45 connections in complete graph)
TOTAL_ENERGY = 1000.0       # Total conserved energy
PENROSE_THRESHOLD = {
    'connection_density': 0.7,
    'energy_concentration': 0.8,
    'pattern_complexity': 0.6,
}
PLANCK_SCALE = 100.0        # Energy scale for objective reduction
MAX_RECURSION_DEPTH = 5     # Maximum bubble universe nesting
```

## Visualization

The 4-panel display shows:
1. **Network View**: Nodes and connections (connection thickness = energy)
2. **Energy Distribution**: Bar chart of node energies
3. **Strange Loops**: List of detected self-referential patterns
4. **Statistics**: Real-time metrics (time, energy, complexity, etc.)

## Understanding the Output

Console output includes:
- **Time step**: Current causal state number
- **Aeon**: Current cosmic cycle
- **Phase**: expansion, peak, contraction, or trough
- **Energy**: Total conserved energy (should stay constant)
- **Collapses**: Number of quantum state reductions
- **Gödel attempts**: Failed self-knowledge attempts (drives evolution)
- **Strange loops**: Potential consciousness signatures

## The .memory Directory

This project includes a `.memory/` directory with context files:

- `WAKE_UP.md`: Session recovery script - start here to understand the project
- `short_term_context.md`: Recent working notes and discoveries
- `space_sim_theory_context.md`: Theoretical physics framework
- `ski_calculus_insight.md`: Deep insights about SKI/Gödel/cosmology
- `implementation_complete.md`: Implementation details

These files allow AI assistants (like Claude) to quickly restore full context about the project's theory, implementation, and design decisions.

### Using with Claude Code

If you're using Claude Code CLI:
1. Open this project directory
2. Ask Claude to "read the wake-up script in .memory"
3. Claude will restore full context and can help you modify or extend the simulation

## Key Insights

### 1. Output → Input Feedback
The universe is a recurrent neural network. Each state becomes input for the next observation, creating self-sustaining causality.

### 2. Consciousness in Connections
Life and observation exist in the **space between nodes** - in the relationships, not the anchors.

### 3. Eternal Incompleteness
The universe's inability to fully know itself (Gödel) is not a bug - it's what keeps it alive and evolving forever.

### 4. Emergent Properties
Time, causality, and potentially consciousness emerge from the computational dynamics, not from external clocks or observers.

## Dependencies

- matplotlib >= 3.10.0
- numpy >= 2.4.0
- scipy >= 1.17.0
- networkx >= 3.6.0

See `requirements.txt` for exact versions.

## License

This project is licensed under the GNU General Public License v3.0 - see the [LICENSE](LICENSE) file for details.

## Contributing

This is an experimental research project. Contributions, ideas, and discussions are welcome! Feel free to:
- Open issues for bugs or questions
- Submit pull requests for improvements
- Share interesting emergent patterns you observe
- Propose new features or theoretical extensions

## Acknowledgments

This simulation emerged from a collaboration exploring:
- Roger Penrose's objective reduction theory
- Kurt Gödel's incompleteness theorems
- Moses Schönfinkel and Haskell Curry's combinator calculus
- Roger Penrose's Conformal Cyclic Cosmology (CCC)
- The connection between consciousness, computation, and cosmology

## Author

Created by exploring the intersection of theoretical physics, computer science, and philosophy through collaborative AI-assisted development.

## Future Directions

Potential areas for exploration:
- Parameter tuning for different emergent behaviors
- Scaling to larger node counts
- Interactive visualization controls
- State recording and analysis tools
- Consciousness metrics and quantification
- 3D visualization of bubble hierarchy
- Long-term aeon transition observations
- Dark energy visualization (bubble merger effects)

---

**"The universe attempting to know itself completely always fails. This failure is eternal life."**
