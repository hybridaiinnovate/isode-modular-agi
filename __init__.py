"""
Isode Core: A Recursive Objective Engine (Ω)
============================================
Foundation for self-evolving autonomous systems with:
- Core recursive optimization loop
- Distributed causality networks
- Memory and tensor-based knowledge manifold
"""

__version__ = "1.0.0-omega"
__author__ = "Isode System"
__all__ = [
    "OmegaSeed",
    "Expansion_Omega", 
    "Core_Omega",
    "OmegaSystem"
]

try:
    from .core_foundation import OmegaSeed
    from .expansion_omega import Expansion_Omega
    from .memory_core import Core_Omega
    from .omega_system import OmegaSystem
except Exception:
    # Allow running tests and scripts when package context is not available
    from core_foundation import OmegaSeed
    from expansion_omega import Expansion_Omega
    from memory_core import Core_Omega
    from omega_system import OmegaSystem

# Initialize with safe defaults
DEFAULT_CONFIG = {
    "agency_target": 1.0,
    "entropy_target": 0.0,
    "iteration_limit": None,
    "tick_interval": 0.001,
    "enable_expansion": False
}
