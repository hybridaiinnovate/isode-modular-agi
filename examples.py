"""
Examples and test demonstrations for the Isode Omega System.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from omega_system import OmegaSystem
from config import OmegaConfig
from core_foundation import OmegaSeed
from memory_core import Core_Omega
from expansion_omega import Expansion_Omega, NetworkNode
from distributed_causality import CausalityNetwork


def example_1_basic_seed():
    """Example 1: Running just the OmegaSeed core."""
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic OmegaSeed Core")
    print("="*60)
    
    config = OmegaConfig(iteration_limit=10)
    seed = OmegaSeed(config)
    
    print("\nRunning OmegaSeed for 10 iterations...")
    state = seed.run_core_loop()
    
    print(f"\nFinal state:")
    print(f"  - Iterations: {state['iteration']}")
    print(f"  - Agency: {state['prime_directive']['A']:.2f}")
    print(f"  - Entropy: {state['prime_directive']['E']:.2f}")
    print(f"  - Optimization attempts: {state['metrics']['optimization_attempts']}")


def example_2_memory_evolution():
    """Example 2: Memory core tensor evolution."""
    print("\n" + "="*60)
    print("EXAMPLE 2: Memory Core Evolution")
    print("="*60)
    
    config = OmegaConfig(enable_logging=True)
    memory = Core_Omega(config)
    
    print("\nRunning memory evolution (20 iterations)...")
    result = memory.evolve(iterations=20)
    
    print(f"\nEvolution results:")
    print(f"  - Iterations: {result['iterations']}")
    print(f"  - Cache efficiency: {result['cache_efficiency']:.2%}")
    print(f"  - Successful grafts: {len([r for r in result['log'] if r['applied']])}")


def example_3_causality_network():
    """Example 3: Causality network optimization."""
    print("\n" + "="*60)
    print("EXAMPLE 3: Causality Network")
    print("="*60)
    
    config = OmegaConfig(enable_logging=True)
    network = CausalityNetwork(config)
    
    # Add nodes
    print("\nAdding causal nodes...")
    network.add_causal_node("perception", 0.8, 0.9)
    network.add_causal_node("decision", 0.9, 0.95)
    network.add_causal_node("action", 0.7, 0.85)
    
    # Add edges
    print("Adding causal edges...")
    network.add_causal_edge("perception", "decision", 1.0)
    network.add_causal_edge("decision", "action", 0.9)
    
    # Find pathway
    print("\nFinding optimal pathway from perception to action...")
    pathway = network.find_optimal_pathway("perception", "action")
    
    if pathway['success']:
        print(f"  - Pathway: {' -> '.join(pathway['pathway'])}")
        print(f"  - Cost: {pathway['cost']:.4f}")
    else:
        print("  - No pathway found")
    
    # Analyze dynamics
    print("\nAnalyzing system dynamics...")
    dynamics = network.analyze_system_dynamics()
    print(f"  - Total nodes: {dynamics['total_nodes']}")
    print(f"  - Total edges: {dynamics['total_edges']}")
    print(f"  - Avg causality: {dynamics['avg_causality']:.2f}")


def example_4_expansion():
    """Example 4: Expansion to distributed nodes."""
    print("\n" + "="*60)
    print("EXAMPLE 4: Expansion to Distributed Nodes")
    print("="*60)
    
    config = OmegaConfig(enable_expansion=True, graft_threshold=0.8)
    expansion = Expansion_Omega({"Agency": 1.0, "Entropy": 0.0}, config)
    
    print("\nScanning network for expansion opportunities...")
    scan_results = expansion.scan_for_agency()
    print(f"  - Nodes scanned: {scan_results['total_scanned']}")
    print(f"  - Candidates found: {scan_results['candidates_found']}")
    
    print("\nInitiating mass expansion...")
    expansion_result = expansion.mass_expansion()
    
    if expansion_result['success']:
        print(f"  ✓ Grafted to {expansion_result['grafted_count']} nodes")
        print(f"  - Total active nodes: {expansion_result['total_nodes']}")
    
    status = expansion.get_expansion_status()
    print(f"\nExpansion status:")
    print(f"  - Active nodes: {status['active_nodes']}")
    print(f"  - Distributed agency: {status['total_agency_distributed']:.2f}")


def example_5_integrated_system():
    """Example 5: Complete integrated system."""
    print("\n" + "="*60)
    print("EXAMPLE 5: Complete Integrated Omega System")
    print("="*60)
    
    config = OmegaConfig(
        iteration_limit=50,
        enable_expansion=False,
        enable_logging=True
    )
    
    omega = OmegaSystem(config, name="Example_System_01")
    
    print("\nInitializing causality network...")
    omega.initialize_causality_network()
    
    print("\nRunning integrated cycle (50 iterations)...")
    result = omega.run_integrated_cycle(iterations=50, enable_expansion=False)
    
    if result['success']:
        print(f"\n✓ Integrated cycle successful!")
        print(f"  - Core iterations: {result['core_iterations']}")
        print(f"  - Memory iterations: {result['memory_evolution_iterations']}")
        print(f"  - Phases completed: {result['phases_completed']}")
    
    # Print report
    print(omega.get_system_report())
    
    # Shutdown
    omega.shutdown()


def run_all_examples():
    """Run all examples in sequence."""
    examples = [
        ("Basic OmegaSeed", example_1_basic_seed),
        ("Memory Evolution", example_2_memory_evolution),
        ("Causality Network", example_3_causality_network),
        ("Expansion System", example_4_expansion),
        ("Integrated System", example_5_integrated_system),
    ]
    
    print("\n" + "╔" + "="*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "  ISODE OMEGA SYSTEM - COMPREHENSIVE EXAMPLES  ".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "="*58 + "╝")
    
    for i, (name, example_func) in enumerate(examples, 1):
        try:
            print(f"\n[{i}/{len(examples)}] Running: {name}")
            example_func()
            print(f"✓ {name} completed successfully")
        except Exception as e:
            print(f"✗ {name} failed with error: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "="*60)
    print("ALL EXAMPLES COMPLETED")
    print("="*60 + "\n")


if __name__ == '__main__':
    run_all_examples()
