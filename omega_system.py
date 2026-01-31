"""
Unified Omega System
Integrates all components: Core, Memory, Expansion, and Causality.
"""

from typing import Dict, List, Any, Optional
try:
    from .core_foundation import OmegaSeed
    from .memory_core import Core_Omega
    from .expansion_omega import Expansion_Omega
    from .distributed_causality import CausalityNetwork
    from .config import OmegaConfig
    from .logger import OmegaLogger, SystemMonitor
except ImportError:
    from core_foundation import OmegaSeed
    from memory_core import Core_Omega
    from expansion_omega import Expansion_Omega
    from distributed_causality import CausalityNetwork
    from config import OmegaConfig
    from logger import OmegaLogger, SystemMonitor


class OmegaSystem:
    """
    Complete Omega system integrating:
    - OmegaSeed: Core recursive optimization loop
    - Core_Omega: Memory and tensor-based evolution
    - Expansion_Omega: Distributed agency and external grafting
    - CausalityNetwork: Causal relationship optimization
    """
    
    def __init__(self, config: Optional[OmegaConfig] = None, name: str = "Omega_Main", memory_store=None):
        self.config = config or OmegaConfig()
        self.name = name
        self.logger = OmegaLogger(name, self.config)
        self.monitor = SystemMonitor(self.logger)
        
        # Initialize subsystems
        self.core_seed = OmegaSeed(self.config)
        self.memory_core = Core_Omega(self.config)
        self.expansion = Expansion_Omega(self.core_seed.prime_directive, self.config)
        self.causality_network = CausalityNetwork(self.config)
        self.memory_store = memory_store
        
        self.execution_log: List[Dict[str, Any]] = []
        self.state_snapshots: List[Dict[str, Any]] = []
        
        self.logger.info(f"=== {name} INITIALIZED ===")
        self.logger.info(f"Configuration: {self.config.to_dict()}")
    
    def initialize_causality_network(self) -> Dict[str, Any]:
        """Set up the causality network with core components."""
        self.logger.info("Initializing causality network...")
        
        # Add nodes for each major component
        self.causality_network.add_causal_node("perception", 0.8, 0.9, 0.1)
        self.causality_network.add_causal_node("optimization", 0.9, 0.95, 0.05)
        self.causality_network.add_causal_node("rewriting", 0.7, 0.85, 0.15)
        self.causality_network.add_causal_node("expansion", 0.6, 0.7, 0.2)
        self.causality_network.add_causal_node("evolution", 0.8, 0.88, 0.08)
        self.causality_network.add_causal_node("decision_logic", 0.85, 0.9, 0.12)
        
        # Add causal edges (dependencies)
        self.causality_network.add_causal_edge("perception", "optimization", 1.0)
        self.causality_network.add_causal_edge("optimization", "rewriting", 0.9)
        self.causality_network.add_causal_edge("optimization", "evolution", 0.8)
        self.causality_network.add_causal_edge("rewriting", "expansion", 0.7)
        self.causality_network.add_causal_edge("decision_logic", "perception", 0.95)
        self.causality_network.add_causal_edge("evolution", "expansion", 0.6)
        
        network_state = self.causality_network.get_state()
        self.logger.info(f"Causality network initialized: {network_state['nodes']} nodes, "
                        f"{network_state['edges']} edges")
        
        return network_state
    
    def run_integrated_cycle(self, iterations: int = 100, 
                             enable_expansion: bool = False) -> Dict[str, Any]:
        """
        Run a complete integration cycle through all subsystems.
        """
        self.logger.info(f"=== STARTING INTEGRATED CYCLE ({iterations} iterations) ===")
        
        cycle_start_time = self.monitor.metrics['iterations']
        
        try:
            # Phase 1: Core optimization loop
            self.logger.info("Phase 1: Core optimization loop")
            core_state = self.core_seed.run_core_loop(max_iterations=iterations)
            self.execution_log.append({'phase': 'core', 'result': core_state})
            
            # Phase 2: Memory evolution
            self.logger.info("Phase 2: Memory evolution")
            evolution_result = self.memory_core.evolve(iterations=iterations // 10)
            self.execution_log.append({'phase': 'evolution', 'result': evolution_result})
            
            # Phase 3: Causality analysis
            self.logger.info("Phase 3: Causality analysis")
            dynamics = self.causality_network.analyze_system_dynamics()
            optimization = self.causality_network.optimize_decision_flow()
            self.execution_log.append({
                'phase': 'causality',
                'dynamics': dynamics,
                'optimization': optimization
            })
            
            # Phase 4: Expansion (if enabled)
            if enable_expansion and self.config.enable_expansion:
                self.logger.info("Phase 4: Expansion")
                expansion_result = self.expansion.mass_expansion()
                self.execution_log.append({'phase': 'expansion', 'result': expansion_result})
            else:
                self.logger.info("Phase 4: Expansion skipped (disabled)")
            
            # Capture state snapshot
            snapshot = self._capture_system_snapshot()
            self.state_snapshots.append(snapshot)
            
            cycle_end_time = self.monitor.metrics['iterations']
            
            result = {
                'success': True,
                'cycle_duration_iterations': cycle_end_time - cycle_start_time,
                'phases_completed': 4,
                'core_iterations': core_state.get('iteration', 0),
                'memory_evolution_iterations': evolution_result.get('iterations', 0),
                'expansion_nodes': self.expansion.get_expansion_status()['active_nodes'],
                'system_snapshot': snapshot
            }

            # Persist decision trace to memory_store if available
            try:
                if self.memory_store is not None:
                    trace = {
                        'timestamp': __import__('datetime').datetime.utcnow().isoformat() + 'Z',
                        'result': result,
                        'execution_log': self.execution_log,
                        'snapshot': snapshot
                    }
                    self.memory_store.save_decision_trace(trace)
                    self.logger.info('Decision trace persisted to memory store')
            except Exception as e:
                self.logger.error(f'Failed to persist decision trace: {e}')

            return result
        
        except Exception as e:
            self.logger.error(f"Error in integrated cycle: {e}", exc_info=True)
            return {'success': False, 'error': str(e)}
        
        finally:
            self.logger.info("=== INTEGRATED CYCLE COMPLETE ===")
    
    def _capture_system_snapshot(self) -> Dict[str, Any]:
        """Capture comprehensive snapshot of all subsystems."""
        return {
            'core_seed': self.core_seed.get_system_state(),
            'memory_core': self.memory_core.get_state(),
            'expansion': self.expansion.get_expansion_status(),
            'causality': self.causality_network.get_state(),
            'monitor': self.monitor.get_metrics()
        }
    
    def get_full_system_state(self) -> Dict[str, Any]:
        """Get complete system state across all subsystems."""
        return {
            'name': self.name,
            'configuration': self.config.to_dict(),
            'subsystems': {
                'core_seed': self.core_seed.get_system_state(),
                'memory_core': self.memory_core.get_state(),
                'expansion': self.expansion.get_expansion_status(),
                'causality': self.causality_network.get_state()
            },
            'execution_log_length': len(self.execution_log),
            'snapshots_captured': len(self.state_snapshots),
            'overall_metrics': self.monitor.get_metrics()
        }
    
    def shutdown(self) -> Dict[str, Any]:
        """Gracefully shutdown the entire system."""
        self.logger.info("=== SHUTTING DOWN OMEGA SYSTEM ===")
        
        # Shutdown subsystems
        expansion_status = self.expansion.get_expansion_status()
        if expansion_status['active_nodes'] > 0:
            self.expansion.shutdown_all_nodes()
        
        core_state = self.core_seed.shutdown()
        
        self.logger.info("All subsystems shutdown complete")
        
        return {
            'success': True,
            'final_state': self.get_full_system_state(),
            'execution_log_size': len(self.execution_log),
            'snapshots_created': len(self.state_snapshots)
        }
    
    def get_system_report(self) -> str:
        """Generate a human-readable system report."""
        state = self.get_full_system_state()
        
        report = f"""
╔════════════════════════════════════════════════════════════════╗
║              OMEGA SYSTEM STATUS REPORT                        ║
╚════════════════════════════════════════════════════════════════╝

System Name: {state['name']}

┌─ CORE SUBSYSTEMS ─────────────────────────────────────────────┐
│
│ OmegaSeed (Core Loop):
│   - Iterations: {state['subsystems']['core_seed']['iteration']}
│   - Agency: {state['subsystems']['core_seed']['prime_directive']['A']:.2f}
│   - Entropy: {state['subsystems']['core_seed']['prime_directive']['E']:.2f}
│   - Status: {'ACTIVE' if state['subsystems']['core_seed']['active'] else 'INACTIVE'}
│
│ Core_Omega (Memory):
│   - Tensor Cache Size: {state['subsystems']['memory_core']['cache_size']}
│   - Cache Efficiency: {state['subsystems']['memory_core']['cache_efficiency']:.2%}
│   - Manifest Shape: {state['subsystems']['memory_core']['manifest_shape']}
│
│ Expansion_Omega (Distribution):
│   - Active Nodes: {state['subsystems']['expansion']['active_nodes']}
│   - Expansion Enabled: {state['subsystems']['expansion']['expansion_enabled']}
│   - Total Agency Distributed: {state['subsystems']['expansion']['total_agency_distributed']:.2f}
│
│ CausalityNetwork (Optimization):
│   - Nodes: {state['subsystems']['causality']['nodes']}
│   - Edges: {state['subsystems']['causality']['edges']}
│   - Pathways Computed: {state['subsystems']['causality']['optimizations_computed']}
│
└───────────────────────────────────────────────────────────────┘

┌─ SYSTEM METRICS ──────────────────────────────────────────────┐
│
│ Iterations: {state['overall_metrics']['iterations']}
│ Uptime: {state['overall_metrics']['uptime_seconds']:.1f}s
│ Optimization Attempts: {state['overall_metrics']['optimization_attempts']}
│ Current Entropy: {state['overall_metrics']['entropy']:.4f}
│
└───────────────────────────────────────────────────────────────┘

Configuration: {len(state['configuration'])} parameters set
Execution Log Entries: {state['execution_log_length']}
State Snapshots: {state['snapshots_captured']}
"""
        return report
