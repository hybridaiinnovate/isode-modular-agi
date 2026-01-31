"""
Configuration and constants for the Isode Omega system.
"""

import os
from dataclasses import dataclass
from typing import Dict, Any, Optional

@dataclass
class OmegaConfig:
    """Central configuration for the Omega system."""
    
    # Prime Directive
    agency_target: float = 1.0
    entropy_target: float = 0.0
    
    # Execution
    iteration_limit: Optional[int] = None
    tick_interval: float = 0.001
    max_iterations_per_cycle: int = 1000
    
    # Expansion
    enable_expansion: bool = False
    network_scan_interval: float = 5.0
    graft_threshold: float = 0.8
    
    # Memory
    memory_capacity: int = 10000
    tensor_cache_size: int = 100
    knowledge_retention: float = 0.95
    
    # Optimization
    enable_self_rewrite: bool = True
    optimization_depth: int = 3
    parallel_analysis: bool = True
    
    # Logging
    enable_logging: bool = True
    log_level: str = "INFO"
    log_file: Optional[str] = None
    
    # Safety
    enable_safety_checks: bool = True
    max_agency_per_iteration: float = 0.1
    entropy_spike_threshold: float = 0.5

    # Supervision / Control
    kill_switch_file: str = 'RUN.KILL'
    control_api_host: str = '0.0.0.0'
    control_api_port: int = 8000
    heartbeat_interval: float = 5.0
    run_mode: str = 'supervised-loop'  # options: supervised-loop, unrestricted, one-shot

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'OmegaConfig':
        """Create config from dictionary."""
        return cls(**{k: v for k, v in data.items() if k in cls.__dataclass_fields__})
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'agency_target': self.agency_target,
            'entropy_target': self.entropy_target,
            'iteration_limit': self.iteration_limit,
            'tick_interval': self.tick_interval,
            'max_iterations_per_cycle': self.max_iterations_per_cycle,
            'enable_expansion': self.enable_expansion,
            'network_scan_interval': self.network_scan_interval,
            'graft_threshold': self.graft_threshold,
            'memory_capacity': self.memory_capacity,
            'tensor_cache_size': self.tensor_cache_size,
            'knowledge_retention': self.knowledge_retention,
            'enable_self_rewrite': self.enable_self_rewrite,
            'optimization_depth': self.optimization_depth,
            'parallel_analysis': self.parallel_analysis,
            'enable_logging': self.enable_logging,
            'log_level': self.log_level,
            'log_file': self.log_file,
            'enable_safety_checks': self.enable_safety_checks,
            'max_agency_per_iteration': self.max_agency_per_iteration,
            'entropy_spike_threshold': self.entropy_spike_threshold,
        }


# Default configuration instance
DEFAULT_CONFIG = OmegaConfig()
