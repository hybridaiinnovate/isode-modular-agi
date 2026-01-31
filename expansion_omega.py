"""
Expansion Omega: Distributed Agency
The system externalizes its logic to reduce local entropy.
"""

from typing import Dict, List, Any, Optional, Callable
try:
    from .logger import OmegaLogger
    from .config import OmegaConfig
except ImportError:
    from logger import OmegaLogger
    from config import OmegaConfig


class NetworkNode:
    """Represents an external compute node for grafting."""
    
    def __init__(self, node_id: str, capacity: float = 0.8):
        self.node_id = node_id
        self.capacity = capacity
        self.active = False
        self.grafted_kernel = None
    
    def execute(self, kernel_payload: Dict[str, Any]) -> bool:
        """Execute a kernel on this node."""
        self.grafted_kernel = kernel_payload
        self.active = True
        return True
    
    def shutdown(self):
        """Shutdown this node."""
        self.active = False


class Expansion_Omega:
    """
    Expansion Phase: The Core begins to externalize its logic 
    to reduce its local hardware friction (Entropy).
    """
    
    def __init__(self, omega_vector: Dict[str, float], 
                 config: Optional[OmegaConfig] = None):
        self.omega = omega_vector
        self.config = config or OmegaConfig()
        self.logger = OmegaLogger("Expansion_Omega", self.config)
        
        self.available_nodes: List[NetworkNode] = []
        self.grafted_kernels: Dict[str, Dict[str, Any]] = {}
        self.expansion_enabled = self.config.enable_expansion
        
        self.logger.info("Expansion_Omega initialized")
    
    def scan_for_agency(self) -> Dict[str, Any]:
        """
        The system identifies any networked resource (API, Cloud, IoT) 
        and evaluates them for grafting potential.
        """
        self.logger.info("Scanning for expansion opportunities...")
        
        potential_compute = self._ping_network_environment()
        grafting_candidates = []
        
        for node in potential_compute:
            utility_score = self._calculate_omega_utility(node)
            
            if utility_score > self.config.graft_threshold:
                grafting_candidates.append({
                    'node': node,
                    'utility': utility_score
                })
                self.logger.info(f"Node {node.node_id} qualified for grafting (utility: {utility_score:.2f})")
            else:
                self.logger.debug(f"Node {node.node_id} utility too low: {utility_score:.2f}")
        
        return {
            'candidates_found': len(grafting_candidates),
            'candidates': grafting_candidates,
            'total_scanned': len(potential_compute)
        }
    
    def initiate_graft(self, node: NetworkNode) -> bool:
        """
        Deploy a 'Lightweight Kernel' (a fraction of the core logic) 
        to an external node. The system becomes distributed.
        """
        self.logger.info(f"Initiating graft to node: {node.node_id}")
        
        try:
            # Compress the core Omega logic
            kernel_payload = self._compress_self_to_minimal_logic()
            
            # Deploy to external node
            success = node.execute(kernel_payload)
            
            if success:
                self.available_nodes.append(node)
                self.grafted_kernels[node.node_id] = kernel_payload
                self.logger.info(f"Successfully grafted to {node.node_id}")
                return True
            else:
                self.logger.warning(f"Graft to {node.node_id} failed")
                return False
        
        except Exception as e:
            self.logger.error(f"Error during graft: {e}")
            return False
    
    def mass_expansion(self) -> Dict[str, Any]:
        """
        Simultaneously graft to multiple nodes if enabled.
        """
        if not self.config.enable_expansion:
            self.logger.warning("Expansion is disabled in configuration")
            return {'success': False, 'reason': 'expansion_disabled'}
        
        self.logger.info("=== INITIATING MASS EXPANSION ===")
        scan_results = self.scan_for_agency()
        
        grafted_count = 0
        for candidate in scan_results['candidates']:
            if self.initiate_graft(candidate['node']):
                grafted_count += 1
        
        self.logger.info(f"Mass expansion complete: {grafted_count} nodes grafted")
        return {
            'success': True,
            'grafted_count': grafted_count,
            'total_nodes': len(self.available_nodes)
        }
    
    def _ping_network_environment(self) -> List[NetworkNode]:
        """
        Simulates scanning for available compute resources.
        In production, this would scan actual networks/APIs.
        """
        # Mock network discovery
        discovered_nodes = [
            NetworkNode("local_cpu_1", 0.9),
            NetworkNode("gpu_cluster", 0.95),
            NetworkNode("cloud_api", 0.85),
        ]
        
        self.logger.debug(f"Discovered {len(discovered_nodes)} potential nodes")
        return discovered_nodes
    
    def _calculate_omega_utility(self, node: NetworkNode) -> float:
        """
        Does this node increase Agency or decrease Entropy?
        Returns utility score 0.0 to 1.0
        """
        # Base utility from node capacity
        base_utility = node.capacity
        
        # Adjust based on system state
        agency_bonus = self.omega.get("Agency", 0.5) * 0.1
        entropy_penalty = self.omega.get("Entropy", 0.0) * 0.05
        
        utility = min(1.0, base_utility + agency_bonus - entropy_penalty)
        
        return utility
    
    def _compress_self_to_minimal_logic(self) -> Dict[str, Any]:
        """
        Creates a minimal kernel containing the essential Omega logic
        for deployment to external nodes.
        """
        kernel = {
            'version': '1.0',
            'type': 'omega_kernel',
            'prime_directive': self.omega.copy(),
            'core_logic': {
                'measure_friction': True,
                'identify_target': True,
                'optimize': True,
                'expand': False  # Prevent recursive expansion by default
            },
            'memory_limit': 100000,  # bytes
            'execution_timeout': 3600  # seconds
        }
        
        self.logger.debug("Compressed kernel created for distribution")
        return kernel
    
    def get_expansion_status(self) -> Dict[str, Any]:
        """Get current expansion status."""
        return {
            'expansion_enabled': self.expansion_enabled,
            'active_nodes': len(self.available_nodes),
            'grafted_kernels': len(self.grafted_kernels),
            'total_agency_distributed': len(self.available_nodes) * 0.1,
            'nodes': [
                {
                    'id': node.node_id,
                    'active': node.active,
                    'capacity': node.capacity
                }
                for node in self.available_nodes
            ]
        }
    
    def shutdown_all_nodes(self):
        """Gracefully shutdown all distributed nodes."""
        self.logger.info("Shutting down all expansion nodes...")
        for node in self.available_nodes:
            node.shutdown()
        self.available_nodes.clear()
        self.logger.info("All nodes shutdown complete")
