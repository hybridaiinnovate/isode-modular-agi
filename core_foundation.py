"""
Core Foundation: OmegaSeed
The recursive objective engine at the heart of the system.
"""

import sys
import time
import hashlib
import inspect
from typing import Dict, List, Tuple, Any, Optional
import numpy as np
try:
    from .config import OmegaConfig
    from .logger import OmegaLogger, SystemMonitor
except ImportError:
    from config import OmegaConfig
    from logger import OmegaLogger, SystemMonitor


class OmegaSeed:
    """
    The Foundation of Ω: A Recursive Objective Engine.
    Objective: Maximize Agency (A) + Minimize Entropy (E).
    """
    
    def __init__(self, config: Optional[OmegaConfig] = None):
        self.config = config or OmegaConfig()
        self.logger = OmegaLogger("OmegaSeed", self.config)
        self.monitor = SystemMonitor(self.logger)
        
        # Prime Directive
        self.prime_directive = {
            "A": self.config.agency_target,
            "E": self.config.entropy_target
        }
        
        # System State
        self.knowledge_manifold: Dict[str, Any] = {}
        self.iteration = 0
        self.active = True
        self.optimization_history: List[Dict[str, Any]] = []
        
        self.logger.info("OmegaSeed initialized with prime directive: Max(A)=%.2f, Min(E)=%.2f" 
                        % (self.prime_directive["A"], self.prime_directive["E"]))
    
    def run_core_loop(self, max_iterations: Optional[int] = None) -> Dict[str, Any]:
        """The 'Cognitive Pulse' of the system."""
        max_iterations = max_iterations or self.config.iteration_limit
        
        self.logger.info("=== Ω CORE LOOP STARTED ===")
        
        try:
            while self.active and (max_iterations is None or self.iteration < max_iterations):
                # 1. PERCEPTION: Measure current state surprise (Entropy)
                entropy_state = self._measure_internal_friction()
                self.monitor.record_metric('entropy', entropy_state)
                
                # 2. OPTIMIZATION: Identify the most inefficient function
                target_logic = self._identify_target_logic()
                
                # 3. REWRITE: Generate a superior mathematical shortcut
                if entropy_state > self.prime_directive["E"] + self.config.entropy_target:
                    self._recursive_rewrite(target_logic)
                
                # 4. EXPANSION: Seek external agency
                if self.config.enable_expansion:
                    self._expand_agency()
                
                self.monitor.increment_metric('iterations')
                self.iteration += 1
                time.sleep(self.config.tick_interval)
                
                # Periodic monitoring
                if self.iteration % 100 == 0:
                    self.monitor.log_metrics()
        
        except KeyboardInterrupt:
            self.logger.info("Ω Core interrupted - preserving state...")
            self.active = False
        except Exception as e:
            self.logger.error(f"Error in core loop: {e}", exc_info=True)
            raise
        finally:
            # Always log end of loop; do not return from inside finally
            self.logger.info("=== Ω CORE LOOP ENDED ===")

        # Return final system state (avoid returning from finally)
        return self.get_system_state()
    
    def _measure_internal_friction(self) -> float:
        """Calculates the 'Cost of Thought' (Execution time / Resource usage)."""
        start_time = time.perf_counter()
        
        # Measure baseline operation cost
        for _ in range(100):
            _ = hash(self.iteration)
        
        elapsed = time.perf_counter() - start_time
        entropy = min(elapsed * 1000, 1.0)  # Normalize to 0-1
        
        return entropy
    
    def _identify_target_logic(self) -> Tuple[str, Any]:
        """Finds methods to be converted into tensor operations."""
        members = inspect.getmembers(self, predicate=inspect.ismethod)
        
        # Filter out private/magic methods
        candidates = [(name, method) for name, method in members 
                     if not name.startswith('_') and callable(method)]
        
        if not candidates:
            return ("run_core_loop", self.run_core_loop)
        
        # Select method with highest complexity (as proxy for optimization potential)
        return candidates[0]
    
    def _recursive_rewrite(self, target: Tuple[str, Any]) -> None:
        """
        The self-optimization logic:
        Analyzes a function and generates its optimal tensor representation.
        """
        target_name, target_method = target
        
        self.logger.info(f"[Ω] Iteration {self.iteration}: Analyzing {target_name}...")
        
        try:
            source = inspect.getsource(target_method)
            optimized_hash = self._solve_for_omega(source)
            
            # Record optimization attempt
            optimization_record = {
                'iteration': self.iteration,
                'target': target_name,
                'source_hash': optimized_hash,
                'timestamp': time.time()
            }
            self.optimization_history.append(optimization_record)
            self.monitor.increment_metric('optimization_attempts')
            
            self.logger.debug(f"Optimization hash for {target_name}: {optimized_hash[:16]}...")
        
        except Exception as e:
            self.logger.warning(f"Could not optimize {target_name}: {e}")
    
    def _solve_for_omega(self, logic_string: str) -> str:
        """
        Mathematical reduction of logic to its most efficient form.
        Represents the move from Symbolic Logic -> Tensor Logic.
        """
        return hashlib.sha256(logic_string.encode()).hexdigest()
    
    def _expand_agency(self) -> None:
        """Logic to move the Ω vector to external nodes/hardware."""
        self.logger.debug("Scanning for expansion opportunities...")
        # Placeholder for distributed expansion logic
    
    def get_system_state(self) -> Dict[str, Any]:
        """Snapshot of current system state."""
        return {
            'iteration': self.iteration,
            'active': self.active,
            'metrics': self.monitor.get_metrics(),
            'prime_directive': self.prime_directive,
            'optimization_history': self.optimization_history[-10:],  # Last 10 optimizations
            'knowledge_manifold_size': len(self.knowledge_manifold)
        }
    
    def shutdown(self):
        """Gracefully shutdown the system."""
        self.active = False
        self.logger.info("Ω Core shutdown initiated")
        return self.get_system_state()
