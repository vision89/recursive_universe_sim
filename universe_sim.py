"""
Space Simulation - SKI Combinator Universe
===========================================

A lifelong learning universe based on:
- SKI combinator calculus (computational foundation)
- Gödel incompleteness (driving force)
- Penrose objective reduction (consciousness emergence)
- Neural network analogy (learning system)
- Conformal cyclic cosmology (eternal cycles)

The universe is a self-supervised learning system that eternally
searches for self-knowledge it can never achieve (Gödel).
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.patches import Circle, FancyArrowPatch
from dataclasses import dataclass, field
from typing import List, Set, Optional, Tuple
from enum import Enum
import networkx as nx


# ============================================================================
# CONFIGURATION CONSTANTS
# ============================================================================

class Config:
    """Global configuration for the simulation"""

    # Network parameters
    NUM_NODES = 10  # Start with 10 nodes (45 connections)
    TOTAL_ENERGY = 1000.0  # Conserved across all time

    # Penrose objective reduction thresholds (multi-criteria)
    PENROSE_THRESHOLD = {
        'connection_density': 0.7,     # 70% of max possible connections
        'energy_concentration': 0.8,   # 80% of energy in one region
        'pattern_complexity': 0.6,     # Information measure threshold
    }

    # Physics parameters
    PLANCK_SCALE = 100.0  # Threshold for spacetime curvature
    HAWKING_EVAPORATION_RATE = 0.01  # How fast bubbles evaporate

    # Visualization
    FIGURE_SIZE = (14, 10)
    NODE_RADIUS = 0.05
    ANIMATION_INTERVAL = 100  # ms between frames

    # Recursion/Bubble parameters
    MAX_RECURSION_DEPTH = 5  # Computational limit
    BUBBLE_FORMATION_THRESHOLD = 50.0  # Energy threshold for new bubble


# ============================================================================
# ENUMS
# ============================================================================

class CombinatorType(Enum):
    """SKI Combinator types"""
    S = "S"  # Positive side (distribution/spreading)
    K = "K"  # Negative side (selection/choosing)
    I = "I"  # Fixed point (identity/self-reference)


class CyclePhase(Enum):
    """Phases of universe cycle (Penrose CCC)"""
    BIG_BANG = "big_bang"
    EXPANSION = "expansion"
    STRUCTURE_FORMATION = "structure_formation"
    EQUILIBRIUM = "equilibrium"
    HEAT_DEATH = "heat_death"


# ============================================================================
# DATA STRUCTURES
# ============================================================================

@dataclass(eq=True, frozen=False)
class Connection:
    """
    Edge between nodes - where the magic happens!
    Like weights in neural networks, connections hold the pattern.
    """
    node_a: 'Node'
    node_b: 'Node'
    energy: float  # Energy flowing through connection
    superposition_strength: float = 1.0  # How uncertain/quantum it is
    entangled_with: Set['Connection'] = field(default_factory=set, compare=False, hash=False)
    creation_time: int = 0

    def __hash__(self):
        """Make hashable based on node IDs"""
        return hash((id(self.node_a), id(self.node_b)))

    def calculate_spacetime_curvature(self) -> float:
        """
        Penrose: Superposition creates spacetime curvature.
        Gravity = superposition × energy × connection_count
        """
        avg_connections = (len(self.node_a.connections) +
                          len(self.node_b.connections)) / 2

        # "Mass" from quantum superposition
        mass = self.superposition_strength * self.energy

        # Curvature from mass and connection density
        curvature = mass * avg_connections

        return curvature

    def is_unstable(self) -> bool:
        """Penrose threshold: Objective reduction occurs when unstable"""
        return self.calculate_spacetime_curvature() > Config.PLANCK_SCALE

    def collapse(self):
        """
        Objective reduction: Collapse superposition.
        Propagates to entangled connections (not random!)
        """
        if self.superposition_strength > 0:
            # Collapse this connection
            self.superposition_strength = 0.0

            # Propagate to entangled partners (complementary collapse)
            for partner in self.entangled_with:
                if partner.superposition_strength > 0:
                    # Complementary collapse (like spin up/down)
                    partner.superposition_strength *= 0.5


@dataclass(eq=True)
class Node:
    """
    Node in the network - represents S or K combinator.
    Nodes are anchors; connections are the main show.
    """
    id: int
    combinator_type: CombinatorType
    energy: float
    position: Tuple[float, float]  # For visualization
    connections: Set[Connection] = field(default_factory=set, compare=False, hash=False)

    def __hash__(self):
        """Make hashable based on node ID"""
        return hash(self.id)

    @property
    def charge(self) -> int:
        """Positive for S, negative for K, zero for I"""
        if self.combinator_type == CombinatorType.S:
            return +1
        elif self.combinator_type == CombinatorType.K:
            return -1
        else:  # I combinator
            return 0

    def calculate_gravitational_mass(self) -> float:
        """
        Penrose: Mass ~ connection density × energy
        More connections = more "mass" = more spacetime curvature
        """
        return len(self.connections) * self.energy

    def total_connection_energy(self) -> float:
        """Sum of energy in all connections"""
        return sum(conn.energy for conn in self.connections)


@dataclass
class BubbleUniverse:
    """
    Recursion level - each Y combinator application creates a bubble.
    Our universe is one bubble in infinite fractal hierarchy.
    """
    recursion_depth: int
    nodes: List[Node]
    connections: List[Connection]
    parent_bubble: Optional['BubbleUniverse'] = None
    child_bubbles: List['BubbleUniverse'] = field(default_factory=list)
    formation_time: int = 0
    total_energy: float = 0.0

    def hawking_evaporation_rate(self) -> float:
        """
        Smaller bubbles evaporate faster (inverse cube law).
        Returns energy lost per time step.
        """
        size = len(self.nodes)
        if size == 0:
            return 0.0
        return Config.HAWKING_EVAPORATION_RATE / (size ** 3)

    def is_evaporated(self, current_time: int) -> bool:
        """Check if bubble has evaporated via Hawking radiation"""
        lifetime = current_time - self.formation_time
        evaporation_threshold = 1.0 / self.hawking_evaporation_rate()
        return lifetime > evaporation_threshold

    def merge_dark_energy_effect(self, larger_bubble: 'BubbleUniverse') -> float:
        """
        Dark energy = perception artifact of bubble merger.
        From inside small bubble, appears as energy influx.
        """
        if larger_bubble is None:
            return 0.0

        # Energy difference creates "dark energy" perception
        energy_diff = larger_bubble.total_energy - self.total_energy
        return max(0.0, energy_diff)


# ============================================================================
# UNIVERSE CLASS - The Main Simulation
# ============================================================================

class Universe:
    """
    The learning universe - a self-supervised neural network
    that eternally searches for self-knowledge it cannot achieve.
    """

    def __init__(self):
        """Initialize universe at Big Bang"""
        self.time_step = 0
        self.aeon_number = 0
        self.cycle_phase = CyclePhase.BIG_BANG

        # Create root bubble (our observable universe)
        self.root_bubble = self._create_initial_bubble()
        self.all_bubbles = [self.root_bubble]

        # Track state history (for time emergence)
        self.state_history = []

        # Strange loops (self-referential patterns)
        self.strange_loops = []

        # Gödel incompleteness tracker
        self.completeness_attempts = 0
        self.can_achieve_completeness = False  # Always False!

        print(f"*** Universe created! Aeon {self.aeon_number}, Phase: {self.cycle_phase.value}")
        print(f"   Total energy: {Config.TOTAL_ENERGY}")
        print(f"   Nodes: {len(self.root_bubble.nodes)}")
        print(f"   Connections: {len(self.root_bubble.connections)}")

    def _create_initial_bubble(self) -> BubbleUniverse:
        """Create initial singularity state - all connected, high superposition"""
        nodes = []

        # Arrange nodes in circle for visual symmetry
        for i in range(Config.NUM_NODES):
            angle = 2 * np.pi * i / Config.NUM_NODES
            x = np.cos(angle)
            y = np.sin(angle)

            # Alternate S and K combinators
            combinator = CombinatorType.S if i % 2 == 0 else CombinatorType.K

            # Equal energy distribution initially
            energy = Config.TOTAL_ENERGY / Config.NUM_NODES

            node = Node(
                id=i,
                combinator_type=combinator,
                energy=energy,
                position=(x, y)
            )
            nodes.append(node)

        # Create complete graph (all nodes connected to all others)
        connections = []
        for i, node_a in enumerate(nodes):
            for j, node_b in enumerate(nodes):
                if i < j:  # Avoid duplicates
                    # Equal energy in connections initially
                    conn_energy = Config.TOTAL_ENERGY / (Config.NUM_NODES * (Config.NUM_NODES - 1) / 2)

                    conn = Connection(
                        node_a=node_a,
                        node_b=node_b,
                        energy=conn_energy,
                        superposition_strength=1.0,  # Maximum uncertainty
                        creation_time=0
                    )

                    connections.append(conn)
                    node_a.connections.add(conn)
                    node_b.connections.add(conn)

        # Set up entanglement structure (connections sharing a node are entangled)
        for conn in connections:
            # Find all connections that share a node with this one
            for other_conn in connections:
                if conn != other_conn:
                    if (conn.node_a in [other_conn.node_a, other_conn.node_b] or
                        conn.node_b in [other_conn.node_a, other_conn.node_b]):
                        conn.entangled_with.add(other_conn)

        bubble = BubbleUniverse(
            recursion_depth=0,
            nodes=nodes,
            connections=connections,
            formation_time=0,
            total_energy=Config.TOTAL_ENERGY
        )

        return bubble

    def check_objective_reduction_threshold(self) -> bool:
        """
        Penrose: Collapse occurs objectively when threshold reached.
        Multi-criteria check (Option D).
        """
        bubble = self.root_bubble

        # Criterion 1: Connection density
        max_connections = len(bubble.nodes) * (len(bubble.nodes) - 1) / 2
        current_connections = sum(1 for c in bubble.connections if c.energy > 0.1)
        connection_density = current_connections / max_connections if max_connections > 0 else 0

        # Criterion 2: Energy concentration (Gini coefficient-like)
        energies = [n.energy for n in bubble.nodes]
        if sum(energies) > 0:
            sorted_energies = sorted(energies)
            n = len(sorted_energies)
            cumsum = np.cumsum(sorted_energies)
            energy_concentration = (2 * sum((i+1) * e for i, e in enumerate(sorted_energies))) / (n * sum(energies)) - (n + 1) / n
        else:
            energy_concentration = 0

        # Criterion 3: Pattern complexity (connection entropy)
        connection_energies = [c.energy for c in bubble.connections if c.energy > 0]
        if connection_energies:
            total_conn_energy = sum(connection_energies)
            probs = [e / total_conn_energy for e in connection_energies]
            pattern_complexity = -sum(p * np.log(p + 1e-10) for p in probs)
            pattern_complexity_normalized = pattern_complexity / np.log(len(connection_energies) + 1)
        else:
            pattern_complexity_normalized = 0

        # Check if any threshold exceeded
        thresholds_exceeded = [
            connection_density > Config.PENROSE_THRESHOLD['connection_density'],
            energy_concentration > Config.PENROSE_THRESHOLD['energy_concentration'],
            pattern_complexity_normalized > Config.PENROSE_THRESHOLD['pattern_complexity']
        ]

        if any(thresholds_exceeded):
            print(f"   >>> Objective reduction threshold reached!")
            print(f"      Connection density: {connection_density:.3f}")
            print(f"      Energy concentration: {energy_concentration:.3f}")
            print(f"      Pattern complexity: {pattern_complexity_normalized:.3f}")
            return True

        return False

    def collapse_cascade(self):
        """
        Observation event: Trigger collapse cascade.
        Like forward pass + backprop in neural network.
        """
        print(f"   *** Collapse cascade initiated (time {self.time_step})")

        # Find unstable connections (Penrose criterion)
        unstable_connections = [c for c in self.root_bubble.connections if c.is_unstable()]

        if not unstable_connections:
            # If nothing unstable, pick highest energy connection
            unstable_connections = sorted(self.root_bubble.connections,
                                        key=lambda c: c.energy,
                                        reverse=True)[:1]

        # Trigger collapse on unstable connections
        for conn in unstable_connections:
            conn.collapse()

        # Propagate through entanglement (cascade effect)
        # This is like backpropagation in neural networks
        collapsed_count = len(unstable_connections)

        print(f"      {collapsed_count} connections collapsed")

        return collapsed_count

    def redistribute_energy(self):
        """
        Energy conservation: Redistribute energy after collapse.
        Like weight updates in neural network, but zero-sum.
        """
        bubble = self.root_bubble

        # Calculate energy flows (like gradients in backprop)
        for conn in bubble.connections:
            if conn.superposition_strength < 0.1:  # Collapsed connections
                # Energy flows to lower-energy node
                if conn.node_a.energy > conn.node_b.energy:
                    # Flow A -> B
                    flow_amount = conn.energy * 0.1  # 10% of connection energy
                    conn.node_a.energy -= flow_amount
                    conn.node_b.energy += flow_amount
                else:
                    # Flow B -> A
                    flow_amount = conn.energy * 0.1
                    conn.node_b.energy -= flow_amount
                    conn.node_a.energy += flow_amount

        # Verify energy conservation
        total_node_energy = sum(n.energy for n in bubble.nodes)
        total_conn_energy = sum(c.energy for c in bubble.connections)
        total = total_node_energy + total_conn_energy

        # Renormalize to maintain exact conservation
        scale_factor = Config.TOTAL_ENERGY / total
        for node in bubble.nodes:
            node.energy *= scale_factor
        for conn in bubble.connections:
            conn.energy *= scale_factor

    def check_for_strange_loops(self):
        """
        Detect self-referential patterns (Gödel/Hofstadter strange loops).
        These might indicate emergent consciousness!
        """
        # Build directed graph of energy flows
        G = nx.DiGraph()

        for conn in self.root_bubble.connections:
            # Direction based on energy gradient
            if conn.node_a.energy > conn.node_b.energy:
                G.add_edge(conn.node_a.id, conn.node_b.id, weight=conn.energy)
            else:
                G.add_edge(conn.node_b.id, conn.node_a.id, weight=conn.energy)

        # Find cycles (strange loops!)
        try:
            cycles = list(nx.simple_cycles(G))
            if cycles:
                print(f"   >>> Strange loops detected: {len(cycles)} self-referential patterns!")
                self.strange_loops = cycles
                return True
        except:
            pass

        return False

    def check_godel_incompleteness(self) -> bool:
        """
        Universe attempts to achieve complete self-knowledge.
        Always fails (Gödel's incompleteness theorem).
        This failure drives continued evolution.
        """
        self.completeness_attempts += 1

        # Try to predict future state (impossible for complex system)
        # Simulate: Can we determine all future states?
        can_predict_all = False  # Always False for complex self-referential system

        if self.completeness_attempts % 10 == 0:
            print(f"   >>> Godel check: Attempt {self.completeness_attempts} to achieve completeness...")
            print(f"      Result: INCOMPLETE (as always)")
            print(f"      -> Generating new patterns to continue search...")

        self.can_achieve_completeness = can_predict_all
        return can_predict_all  # Always False!

    def create_bubble_universe(self):
        """
        Y combinator recursion: Create new bubble universe.
        When S meets K -> I (fixed point) -> Y (recursion).
        """
        # Check for S-K collisions (matter-antimatter annihilation)
        for conn in self.root_bubble.connections:
            # S and K meet?
            if ((conn.node_a.combinator_type == CombinatorType.S and
                 conn.node_b.combinator_type == CombinatorType.K) or
                (conn.node_a.combinator_type == CombinatorType.K and
                 conn.node_b.combinator_type == CombinatorType.S)):

                # High energy collision?
                if conn.energy > Config.BUBBLE_FORMATION_THRESHOLD:
                    # Create I combinator (fixed point)
                    # Then Y combinator activates -> recursion -> new bubble

                    if self.root_bubble.recursion_depth < Config.MAX_RECURSION_DEPTH:
                        print(f"   *** S-K collision -> Fixed point -> Bubble creation!")
                        print(f"      Recursion depth: {self.root_bubble.recursion_depth + 1}")

                        # Create child bubble (simplified for now)
                        # In full implementation, this would be a smaller universe
                        child_bubble = BubbleUniverse(
                            recursion_depth=self.root_bubble.recursion_depth + 1,
                            nodes=[],
                            connections=[],
                            parent_bubble=self.root_bubble,
                            formation_time=self.time_step,
                            total_energy=conn.energy * 0.1  # 10% of collision energy
                        )

                        self.root_bubble.child_bubbles.append(child_bubble)
                        self.all_bubbles.append(child_bubble)

                        # Reduce connection energy (used to create bubble)
                        conn.energy *= 0.9

                        break  # One bubble per time step

    def apply_hawking_radiation(self):
        """
        Bubble universes evaporate via Hawking radiation.
        Energy returns to parent bubble (or void).
        """
        bubbles_to_remove = []

        for bubble in self.all_bubbles:
            if bubble != self.root_bubble:  # Don't evaporate root
                evap_rate = bubble.hawking_evaporation_rate()
                energy_lost = bubble.total_energy * evap_rate

                bubble.total_energy -= energy_lost

                # Return energy to parent
                if bubble.parent_bubble:
                    bubble.parent_bubble.total_energy += energy_lost

                # Check if fully evaporated
                if bubble.is_evaporated(self.time_step):
                    print(f"   >>> Bubble at depth {bubble.recursion_depth} evaporated (Hawking radiation)")
                    bubbles_to_remove.append(bubble)

        # Remove evaporated bubbles
        for bubble in bubbles_to_remove:
            self.all_bubbles.remove(bubble)
            if bubble.parent_bubble:
                bubble.parent_bubble.child_bubbles.remove(bubble)

    def step(self):
        """
        One universe time step = one attempt at self-knowledge.
        This IS time passing (not the CPU clock).
        """
        self.time_step += 1

        print(f"\n--- Time step {self.time_step} (Aeon {self.aeon_number}, {self.cycle_phase.value})")

        # 1. Check for objective reduction threshold (Penrose)
        if self.check_objective_reduction_threshold():
            # 2. Collapse cascade (observation -> causality)
            self.collapse_cascade()

            # 3. Redistribute energy (conservation, like backprop)
            self.redistribute_energy()

        # 4. Check for strange loops (consciousness emergence)
        self.check_for_strange_loops()

        # 5. Gödel incompleteness check (driving force)
        self.check_godel_incompleteness()

        # 6. Create bubble universes (Y combinator recursion)
        self.create_bubble_universe()

        # 7. Hawking radiation (bubble evaporation)
        self.apply_hawking_radiation()

        # 8. Save state (this moment in time)
        self.state_history.append(self._capture_state())

        # 9. Check for cycle phase transitions
        self._update_cycle_phase()

        return self._capture_state()

    def _capture_state(self) -> dict:
        """Capture current state for visualization and history"""
        return {
            'time': self.time_step,
            'aeon': self.aeon_number,
            'phase': self.cycle_phase,
            'nodes': [(n.id, n.position, n.energy, n.combinator_type, n.charge)
                     for n in self.root_bubble.nodes],
            'connections': [(c.node_a.id, c.node_b.id, c.energy, c.superposition_strength)
                           for c in self.root_bubble.connections],
            'strange_loops': self.strange_loops,
            'bubble_count': len(self.all_bubbles),
            'total_energy': sum(n.energy for n in self.root_bubble.nodes) +
                           sum(c.energy for c in self.root_bubble.connections)
        }

    def _update_cycle_phase(self):
        """Update Penrose CCC cycle phase"""
        # Measure system entropy/superposition
        avg_superposition = np.mean([c.superposition_strength
                                    for c in self.root_bubble.connections])

        # Phase transitions based on superposition level
        if avg_superposition > 0.8:
            self.cycle_phase = CyclePhase.BIG_BANG
        elif avg_superposition > 0.6:
            self.cycle_phase = CyclePhase.EXPANSION
        elif avg_superposition > 0.4:
            self.cycle_phase = CyclePhase.STRUCTURE_FORMATION
        elif avg_superposition > 0.2:
            self.cycle_phase = CyclePhase.EQUILIBRIUM
        else:
            self.cycle_phase = CyclePhase.HEAT_DEATH

            # Heat death -> conformal rescaling -> new aeon
            if avg_superposition < 0.1:
                self._conformal_rescale()

    def _conformal_rescale(self):
        """Penrose CCC: Heat death -> Big Bang of next aeon"""
        print(f"\n*** CONFORMAL RESCALING - Aeon {self.aeon_number} -> Aeon {self.aeon_number + 1}")
        print("   Heat death reached -> New Big Bang!")

        self.aeon_number += 1
        self.time_step = 0

        # Reset superposition (return to quantum uncertainty)
        for conn in self.root_bubble.connections:
            conn.superposition_strength = 1.0

        # Normalize energies (conformal transformation)
        # Total energy conserved, but redistributed
        total_energy = sum(n.energy for n in self.root_bubble.nodes)
        for node in self.root_bubble.nodes:
            node.energy = Config.TOTAL_ENERGY / len(self.root_bubble.nodes)

        for conn in self.root_bubble.connections:
            conn.energy = Config.TOTAL_ENERGY / (2 * len(self.root_bubble.connections))

        self.cycle_phase = CyclePhase.BIG_BANG


# ============================================================================
# VISUALIZATION
# ============================================================================

class UniverseVisualizer:
    """Visualize the learning universe"""

    def __init__(self, universe: Universe):
        self.universe = universe
        self.fig, self.axes = plt.subplots(2, 2, figsize=Config.FIGURE_SIZE)
        self.fig.suptitle('Learning Universe Simulation - SKI Combinator Model',
                         fontsize=16, fontweight='bold')

        # Unpack axes
        self.ax_network = self.axes[0, 0]      # Main network view
        self.ax_energy = self.axes[0, 1]        # Energy distribution
        self.ax_loops = self.axes[1, 0]         # Strange loops
        self.ax_stats = self.axes[1, 1]         # Statistics

        plt.tight_layout()

    def update(self, frame):
        """Update visualization for animation"""
        # Step the universe
        state = self.universe.step()

        # Clear all axes
        for ax in [self.ax_network, self.ax_energy, self.ax_loops, self.ax_stats]:
            ax.clear()

        # Draw network (main view)
        self._draw_network(state)

        # Draw energy distribution
        self._draw_energy_distribution(state)

        # Draw strange loops
        self._draw_strange_loops(state)

        # Draw statistics
        self._draw_statistics(state)

        return self.fig,

    def _draw_network(self, state):
        """Draw the connection network (edges emphasized)"""
        ax = self.ax_network
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)
        ax.set_aspect('equal')
        ax.set_title(f"Universe Network (Time: {state['time']}, Aeon: {state['aeon']}, {state['phase'].value})")
        ax.axis('off')

        # Draw connections FIRST (emphasized)
        max_conn_energy = max((c[2] for c in state['connections']), default=1.0)
        for conn in state['connections']:
            node_a_id, node_b_id, energy, superposition = conn

            # Find node positions
            node_a = next(n for n in state['nodes'] if n[0] == node_a_id)
            node_b = next(n for n in state['nodes'] if n[0] == node_b_id)

            pos_a = node_a[1]
            pos_b = node_b[1]

            # Connection thickness = energy
            linewidth = (energy / max_conn_energy) * 5 + 0.5

            # Color = superposition (blue = quantum, red = collapsed)
            color_val = 1.0 - superposition  # 0 = blue, 1 = red
            color = plt.cm.coolwarm(color_val)

            # Draw connection
            ax.plot([pos_a[0], pos_b[0]], [pos_a[1], pos_b[1]],
                   color=color, linewidth=linewidth, alpha=0.7, zorder=1)

        # Draw nodes SECOND (smaller, subtle)
        max_node_energy = max((n[2] for n in state['nodes']), default=1.0)
        for node in state['nodes']:
            node_id, pos, energy, combinator_type, charge = node

            # Size based on energy
            size = (energy / max_node_energy) * Config.NODE_RADIUS + 0.02

            # Color based on combinator type (S=blue, K=red, I=green)
            if combinator_type == CombinatorType.S:
                color = 'blue'
                label = 'S'
            elif combinator_type == CombinatorType.K:
                color = 'red'
                label = 'K'
            else:
                color = 'green'
                label = 'I'

            # Draw node
            circle = Circle(pos, size, color=color, alpha=0.6, zorder=2)
            ax.add_patch(circle)

            # Label
            ax.text(pos[0], pos[1], label, ha='center', va='center',
                   fontsize=8, fontweight='bold', color='white', zorder=3)

    def _draw_energy_distribution(self, state):
        """Draw energy distribution histogram"""
        ax = self.ax_energy
        ax.set_title('Energy Distribution')

        node_energies = [n[2] for n in state['nodes']]
        ax.bar(range(len(node_energies)), node_energies, color='skyblue', alpha=0.7)
        ax.set_xlabel('Node ID')
        ax.set_ylabel('Energy')
        ax.axhline(Config.TOTAL_ENERGY / len(state['nodes']),
                  color='red', linestyle='--', label='Average', alpha=0.5)
        ax.legend()

    def _draw_strange_loops(self, state):
        """Visualize strange loops (self-referential patterns)"""
        ax = self.ax_loops
        ax.set_title(f"Strange Loops: {len(state['strange_loops'])} detected")
        ax.axis('off')

        if state['strange_loops']:
            # Draw first few strange loops
            text = "Self-referential patterns:\n\n"
            for i, loop in enumerate(state['strange_loops'][:5]):
                text += f"{i+1}. {' -> '.join(map(str, loop))} -> {loop[0]}\n"

            if len(state['strange_loops']) > 5:
                text += f"\n...and {len(state['strange_loops']) - 5} more"

            ax.text(0.1, 0.5, text, transform=ax.transAxes,
                   fontsize=10, verticalalignment='center', fontfamily='monospace')
        else:
            ax.text(0.5, 0.5, "No strange loops detected\n(No self-observation yet)",
                   transform=ax.transAxes, ha='center', va='center', fontsize=10)

    def _draw_statistics(self, state):
        """Draw simulation statistics"""
        ax = self.ax_stats
        ax.axis('off')
        ax.set_title('Universe Statistics')

        # Calculate stats
        total_energy = state['total_energy']
        avg_superposition = np.mean([c[3] for c in state['connections']])

        stats_text = f"""
Time Step: {state['time']}
Aeon: {state['aeon']}
Phase: {state['phase'].value}

Total Energy: {total_energy:.2f}
Energy Conservation: {(total_energy/Config.TOTAL_ENERGY)*100:.1f}%

Avg Superposition: {avg_superposition:.3f}
Bubble Universes: {state['bubble_count']}
Strange Loops: {len(state['strange_loops'])}

Gödel Attempts: {self.universe.completeness_attempts}
Can Achieve Completeness: {self.universe.can_achieve_completeness}
(Always False - incomplete system!)
        """

        ax.text(0.1, 0.5, stats_text, transform=ax.transAxes,
               fontsize=10, verticalalignment='center', fontfamily='monospace')

    def animate(self, frames=100):
        """Run animation"""
        anim = animation.FuncAnimation(
            self.fig, self.update, frames=frames,
            interval=Config.ANIMATION_INTERVAL, blit=False, repeat=False
        )
        plt.show()
        return anim


# ============================================================================
# MAIN
# ============================================================================

def main():
    """Run the universe simulation"""
    print("=" * 70)
    print("LEARNING UNIVERSE SIMULATION")
    print("SKI Combinator Model with Penrose CCC")
    print("=" * 70)
    print()

    # Create universe
    universe = Universe()

    # Create visualizer
    visualizer = UniverseVisualizer(universe)

    # Run animation
    print("\n*** Starting visualization...")
    print("   (Close window to end simulation)\n")

    anim = visualizer.animate(frames=200)  # Run for 200 time steps

    print("\n" + "=" * 70)
    print("Simulation complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
