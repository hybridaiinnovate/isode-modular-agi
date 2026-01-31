"""
Distributed Causality Network
Maps causal relationships and optimizes decision pathways.
"""

import numpy as np
from typing import Dict, List, Set, Tuple, Any, Optional
from dataclasses import dataclass
try:
    from .logger import OmegaLogger
    from .config import OmegaConfig
except ImportError:
    from logger import OmegaLogger
    from config import OmegaConfig


@dataclass
class CausalNode:
    """Represents a causal entity in the network."""
    node_id: str
    causality_score: float  # 0.0 to 1.0, how likely this causes others
    impact_magnitude: float  # 0.0 to 1.0, how much it affects the system
    entropy_delta: float  # Change in system entropy
    dependencies: Set[str] = None
    
    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = set()


class CausalityNetwork:
    """
    Maps causal relationships between system components.
    Optimizes the decision pathway to maximize Agency and minimize Entropy.
    """
    
    def __init__(self, config: Optional[OmegaConfig] = None):
        self.config = config or OmegaConfig()
        self.logger = OmegaLogger("CausalityNetwork", self.config)
        
        self.nodes: Dict[str, CausalNode] = {}
        self.edges: Dict[str, List[Tuple[str, float]]] = {}  # source -> [(target, weight), ...]
        self.optimization_history: List[Dict[str, Any]] = []
        
        self.logger.info("Causality Network initialized")
    
    def add_causal_node(self, node_id: str, causality_score: float = 0.5,
                       impact_magnitude: float = 0.5, entropy_delta: float = 0.0) -> CausalNode:
        """Add a node to the causality network."""
        node = CausalNode(
            node_id=node_id,
            causality_score=min(1.0, max(0.0, causality_score)),
            impact_magnitude=min(1.0, max(0.0, impact_magnitude)),
            entropy_delta=entropy_delta
        )
        self.nodes[node_id] = node
        self.edges[node_id] = []
        self.logger.debug(f"Added causal node: {node_id} (causality={causality_score:.2f})")
        return node
    
    def add_causal_edge(self, source: str, target: str, weight: float = 1.0) -> bool:
        """Add a causal relationship between nodes."""
        if source not in self.nodes or target not in self.nodes:
            self.logger.warning(f"Cannot add edge: nodes {source} or {target} not found")
            return False
        
        if source not in self.edges:
            self.edges[source] = []
        
        self.edges[source].append((target, weight))
        self.nodes[target].dependencies.add(source)
        
        self.logger.debug(f"Added edge: {source} -> {target} (weight={weight:.2f})")
        return True
    
    def compute_causal_matrix(self) -> np.ndarray:
        """
        Generate adjacency matrix representing causal relationships.
        """
        node_ids = sorted(self.nodes.keys())
        n = len(node_ids)
        matrix = np.zeros((n, n))
        
        id_to_idx = {node_id: i for i, node_id in enumerate(node_ids)}
        
        for source, targets in self.edges.items():
            source_idx = id_to_idx[source]
            for target, weight in targets:
                target_idx = id_to_idx[target]
                matrix[source_idx, target_idx] = weight
        
        self.logger.debug(f"Causal matrix computed: {matrix.shape}")
        return matrix
    
    def find_optimal_pathway(self, start_node: str, end_node: str, 
                            optimization_metric: str = "min_entropy") -> Dict[str, Any]:
        """
        Find the optimal causal pathway between two nodes.
        Uses dynamic programming to minimize entropy or maximize agency.
        """
        if start_node not in self.nodes or end_node not in self.nodes:
            self.logger.warning(f"Invalid nodes: {start_node} or {end_node}")
            return {'success': False}
        
        # Simple pathfinding (can be enhanced with Dijkstra/A*)
        pathway = self._dfs_pathway(start_node, end_node, set())
        
        if pathway:
            cost = self._calculate_pathway_cost(pathway, optimization_metric)
            self.logger.info(f"Found pathway {start_node} -> {end_node} (cost={cost:.2f})")
            
            result = {
                'success': True,
                'start': start_node,
                'end': end_node,
                'pathway': pathway,
                'cost': cost,
                'metric': optimization_metric
            }
            self.optimization_history.append(result)
            return result
        
        self.logger.warning(f"No pathway found from {start_node} to {end_node}")
        return {'success': False, 'start': start_node, 'end': end_node}
    
    def _dfs_pathway(self, current: str, target: str, visited: Set[str]) -> Optional[List[str]]:
        """Depth-first search for pathway."""
        if current == target:
            return [current]
        
        visited.add(current)
        
        if current in self.edges:
            for neighbor, _ in self.edges[current]:
                if neighbor not in visited:
                    pathway = self._dfs_pathway(neighbor, target, visited)
                    if pathway:
                        return [current] + pathway
        
        return None
    
    def _calculate_pathway_cost(self, pathway: List[str], metric: str = "min_entropy") -> float:
        """Calculate cost of a pathway based on the metric."""
        total_cost = 0.0
        
        for node_id in pathway:
            node = self.nodes[node_id]
            if metric == "min_entropy":
                # Lower entropy delta is better
                total_cost += node.entropy_delta
            elif metric == "max_agency":
                # Higher causality score is better (negate for cost)
                total_cost -= node.causality_score
            else:
                # Default: balanced approach
                total_cost += node.entropy_delta - node.causality_score * 0.5
        
        return total_cost
    
    def analyze_system_dynamics(self) -> Dict[str, Any]:
        """
        Analyze the overall system dynamics based on causal relationships.
        """
        self.logger.info("Analyzing system dynamics...")
        
        analysis = {
            'total_nodes': len(self.nodes),
            'total_edges': sum(len(edges) for edges in self.edges.values()),
            'avg_causality': np.mean([n.causality_score for n in self.nodes.values()]),
            'avg_impact': np.mean([n.impact_magnitude for n in self.nodes.values()]),
            'total_entropy_delta': sum(n.entropy_delta for n in self.nodes.values()),
            'high_causality_nodes': [
                node_id for node_id, node in self.nodes.items()
                if node.causality_score > 0.7
            ],
            'pathways_computed': len(self.optimization_history)
        }
        
        self.logger.info(f"System dynamics: {analysis}")
        return analysis
    
    def optimize_decision_flow(self) -> Dict[str, Any]:
        """
        Optimize the flow of decisions through the causal network.
        Identifies critical bottlenecks and high-entropy paths.
        """
        self.logger.info("Optimizing decision flow...")
        
        # Find nodes with high entropy delta (problematic)
        problematic_nodes = [
            (node_id, node.entropy_delta)
            for node_id, node in self.nodes.items()
            if node.entropy_delta > 0.5
        ]
        
        # Find nodes with high causality (influential)
        influential_nodes = [
            (node_id, node.causality_score)
            for node_id, node in self.nodes.items()
            if node.causality_score > 0.7
        ]
        
        optimization_result = {
            'problematic_nodes': sorted(problematic_nodes, key=lambda x: x[1], reverse=True),
            'influential_nodes': sorted(influential_nodes, key=lambda x: x[1], reverse=True),
            'recommendation': "Reduce entropy in problematic nodes using influential nodes' logic"
        }
        
        self.logger.info(f"Optimization recommendations: {len(problematic_nodes)} problematic nodes found")
        return optimization_result
    
    def get_state(self) -> Dict[str, Any]:
        """Get current state of the causality network."""
        return {
            'nodes': len(self.nodes),
            'edges': sum(len(e) for e in self.edges.values()),
            'optimizations_computed': len(self.optimization_history),
            'dynamics': self.analyze_system_dynamics()
        }
