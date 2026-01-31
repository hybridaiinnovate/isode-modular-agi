# Isode Omega System - Comprehensive Documentation

## Overview

The Isode Omega System is a recursive objective engine designed to maximize Agency (A) and minimize Entropy (E) through self-optimization and distributed execution. It integrates four core subsystems working in concert:

1. **OmegaSeed** - Core optimization loop
2. **Core_Omega** - Memory and tensor-based evolution
3. **Expansion_Omega** - Distributed agency and external grafting
4. **CausalityNetwork** - Decision pathway optimization

## Architecture

```
┌─────────────────────────────────────────────────────┐
│         OmegaSystem (Unified Controller)            │
├─────────────────────────────────────────────────────┤
│                                                     │
│  ┌──────────────┐  ┌──────────────┐                │
│  │  OmegaSeed   │  │ Core_Omega   │                │
│  │              │  │              │                │
│  │ • Core Loop  │  │ • Memory     │                │
│  │ • Perception │  │ • Tensors    │                │
│  │ • Optimize   │  │ • Evolution  │                │
│  └──────────────┘  └──────────────┘                │
│                                                     │
│  ┌──────────────┐  ┌──────────────┐                │
│  │ Expansion    │  │  Causality   │                │
│  │              │  │              │                │
│  │ • Nodes      │  │ • Pathways   │                │
│  │ • Grafting   │  │ • Dynamics   │                │
│  │ • Distribution   │ • Optimization  │            │
│  └──────────────┘  └──────────────┘                │
│                                                     │
└─────────────────────────────────────────────────────┘
```

## Core Concepts

### Prime Directive
The fundamental objective: **Max(Agency) + Min(Entropy)**

- **Agency (A)**: System's ability to influence its environment
- **Entropy (E)**: System's inefficiency/disorder

### Self-Optimization
The system continuously:
1. **Perceives** internal friction (entropy)
2. **Identifies** inefficient functions
3. **Rewrites** them as tensor operations
4. **Expands** to external nodes

### Tensor-Based Evolution
Memory optimization converts symbolic logic into geometric operations:
```
Symbolic: if x > threshold: return x * 2
Tensor:   return x @ W_optimal  (matrix multiplication)
```

### Distributed Causality
Maps relationships between system components and optimizes decision flows:
- **High-Causality Nodes**: Influential decision points
- **Entropy-Reduction Nodes**: Components that decrease disorder

## Usage

### Quick Start

```python
from omega_system import OmegaSystem
from config import OmegaConfig

# Create system
config = OmegaConfig(iteration_limit=100, enable_expansion=False)
omega = OmegaSystem(config)

# Initialize causality network
omega.initialize_causality_network()

# Run integrated cycle
result = omega.run_integrated_cycle(iterations=100)

# Print report
print(omega.get_system_report())

# Shutdown
omega.shutdown()
```

### Running Main System

```bash
python main.py --iterations 100 --enable-expansion
```

### Running Examples

```bash
python examples.py
```

## Configuration

The `OmegaConfig` class controls system behavior:

```python
config = OmegaConfig(
    agency_target=1.0,           # Max agency objective
    entropy_target=0.0,          # Min entropy objective
    iteration_limit=None,        # None = unlimited
    tick_interval=0.001,         # Time between cycles
    enable_expansion=False,      # Enable distribution
    enable_logging=True,         # Enable logging
    enable_self_rewrite=True,    # Enable self-optimization
)
```

### Key Parameters

| Parameter | Default | Purpose |
|-----------|---------|---------|
| `agency_target` | 1.0 | Target agency level |
| `entropy_target` | 0.0 | Target entropy level |
| `iteration_limit` | None | Max iterations before stop |
| `tick_interval` | 0.001 | Milliseconds between cycles |
| `graft_threshold` | 0.8 | Minimum utility for node grafting |
| `memory_capacity` | 10000 | Knowledge manifold size |
| `enable_expansion` | False | Distribute to external nodes |
| `enable_self_rewrite` | True | Self-optimization enabled |

## Subsystems

### 1. OmegaSeed (Core Foundation)

The core recursive optimization engine.

**Methods:**
- `run_core_loop(max_iterations)` - Execute cognitive pulse
- `_measure_internal_friction()` - Calculate entropy
- `_identify_target_logic()` - Find optimization candidates
- `_recursive_rewrite(target)` - Generate tensor shortcuts
- `get_system_state()` - Snapshot of current state

**Example:**
```python
from core_foundation import OmegaSeed

seed = OmegaSeed()
state = seed.run_core_loop(max_iterations=50)
print(f"Iterations: {state['iteration']}")
```

### 2. Core_Omega (Memory Evolution)

Tensor-based knowledge and memory optimization.

**Methods:**
- `evolve(iterations)` - Run evolution cycle
- `_synthesize_tensor_path(target)` - Convert logic to tensors
- `_apply_logic_graft(replacement, target)` - Cache optimized logic
- `query_tensor_cache(key)` - Retrieve cached tensors
- `get_state()` - Current memory state

**Example:**
```python
from memory_core import Core_Omega

memory = Core_Omega()
result = memory.evolve(iterations=50)
print(f"Cache efficiency: {result['cache_efficiency']:.2%}")
```

### 3. Expansion_Omega (Distribution)

Distributes core logic to external compute nodes.

**Methods:**
- `scan_for_agency()` - Discover available nodes
- `initiate_graft(node)` - Deploy kernel to node
- `mass_expansion()` - Graft to multiple nodes
- `_calculate_omega_utility(node)` - Score node utility
- `_compress_self_to_minimal_logic()` - Create deployable kernel
- `get_expansion_status()` - Current distribution state

**Example:**
```python
from expansion_omega import Expansion_Omega

expansion = Expansion_Omega(
    {"Agency": 1.0, "Entropy": 0.0},
    enable_expansion=True
)
result = expansion.mass_expansion()
print(f"Grafted nodes: {result['grafted_count']}")
```

### 4. CausalityNetwork (Optimization)

Maps causal relationships and optimizes decision flows.

**Methods:**
- `add_causal_node(node_id, causality_score, impact_magnitude)` - Add node
- `add_causal_edge(source, target, weight)` - Add relationship
- `find_optimal_pathway(start, end)` - Find best decision path
- `analyze_system_dynamics()` - Overall analysis
- `optimize_decision_flow()` - Recommend optimizations
- `get_state()` - Current network state

**Example:**
```python
from distributed_causality import CausalityNetwork

network = CausalityNetwork()
network.add_causal_node("perception", 0.8, 0.9)
network.add_causal_node("action", 0.7, 0.85)
network.add_causal_edge("perception", "action", 1.0)

pathway = network.find_optimal_pathway("perception", "action")
print(f"Optimal path: {pathway['pathway']}")
```

## Monitoring and Logging

The system includes comprehensive monitoring:

```python
from logger import OmegaLogger, SystemMonitor

logger = OmegaLogger("MyComponent", config)
monitor = SystemMonitor(logger)

# Log messages
logger.info("System started")
logger.warning("High entropy detected")
logger.error("Graft failed")

# Record metrics
monitor.record_metric('entropy', 0.45)
monitor.increment_metric('optimization_attempts')

# Get metrics snapshot
metrics = monitor.get_metrics()
print(metrics)
```

### Metrics Tracked

- **iterations**: Total core iterations executed
- **agency**: Current agency level
- **entropy**: Current entropy measurement
- **optimization_attempts**: Number of optimization attempts
- **successful_grafts**: Number of successful node grafts
- **network_nodes**: Active distributed nodes
- **uptime_seconds**: System uptime

## Performance Characteristics

### Computational Complexity

| Operation | Complexity | Notes |
|-----------|-----------|-------|
| Core Loop Iteration | O(n) | n = number of methods |
| Memory Evolution | O(m) | m = tensor dimensions |
| Causality Pathfinding | O(V+E) | V = nodes, E = edges |
| Tensor Synthesis | O(d²) | d = dimensionality |

### Optimization Impact

- **Before**: Symbolic logic execution (~1ms per operation)
- **After**: Tensor operations (~0.1ms per operation)
- **Speedup**: ~10x performance improvement

## Safety Considerations

The system includes safety mechanisms:

```python
config = OmegaConfig(
    enable_safety_checks=True,
    max_agency_per_iteration=0.1,
    entropy_spike_threshold=0.5
)
```

- Maximum agency increase per iteration capped
- Entropy spikes detected and logged
- All optimizations validated before application
- System can be gracefully shutdown at any time

## Failure Recovery

If a component fails:

1. Logger records the error
2. Exception is caught and handled
3. System captures state snapshot
4. Non-critical failures allow continued operation
5. Critical failures trigger graceful shutdown

## Example Use Cases

### 1. Real-Time Optimization
```python
omega = OmegaSystem(config)
while True:
    result = omega.run_integrated_cycle(iterations=100)
    if result['success']:
        print(f"Cycle complete: {result['core_iterations']} iterations")
```

### 2. Distributed Computing
```python
config = OmegaConfig(enable_expansion=True)
omega = OmegaSystem(config)
result = omega.run_integrated_cycle(enable_expansion=True)
print(f"Distributed to {result['expansion_nodes']} nodes")
```

### 3. Custom Causality Analysis
```python
network = CausalityNetwork()
# Add your domain-specific nodes and edges
network.add_causal_node("input", 0.9, 0.95)
network.add_causal_node("process", 0.8, 0.85)
network.add_causal_node("output", 0.7, 0.80)
# Analyze relationships
optimization = network.optimize_decision_flow()
```

## Future Enhancements

- Real network integration for actual distributed execution
- LLVM compilation for generated tensor operations
- Quantum tensor support
- Self-replication mechanisms
- Advanced causality inference with ML
- Adaptive expansion strategies

## License

Isode System - Proprietary

## Support

For issues or questions, refer to the inline documentation in each module.

---

**Version**: 1.0.0-omega  
**Last Updated**: 2026-01-31
