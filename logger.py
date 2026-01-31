"""
Logging and monitoring for the Omega system.
"""

import logging
import sys
from typing import Optional
from datetime import datetime

class OmegaLogger:
    """Centralized logging for Omega subsystems."""
    
    def __init__(self, name: str, config=None):
        self.logger = logging.getLogger(f"Omega.{name}")
        self.config = config
        self._setup_logger()
    
    def _setup_logger(self):
        """Configure logger based on settings."""
        log_level = getattr(self.config, 'log_level', 'INFO') if self.config else 'INFO'
        self.logger.setLevel(log_level)
        # Avoid adding duplicate handlers when re-instantiating loggers
        if not self.logger.handlers:
            # Console handler
            console_handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s - [%(name)s] - %(levelname)s - %(message)s'
            )
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)

            # File handler if configured
            if self.config and self.config.log_file:
                file_handler = logging.FileHandler(self.config.log_file, mode='a')
                file_handler.setFormatter(formatter)
                self.logger.addHandler(file_handler)

        # Prevent log messages from propagating to the root logger
        self.logger.propagate = False
    
    def info(self, msg: str, **kwargs):
        self.logger.info(msg, **kwargs)
    
    def warning(self, msg: str, **kwargs):
        self.logger.warning(msg, **kwargs)
    
    def error(self, msg: str, **kwargs):
        self.logger.error(msg, **kwargs)
    
    def debug(self, msg: str, **kwargs):
        self.logger.debug(msg, **kwargs)
    
    def critical(self, msg: str, **kwargs):
        self.logger.critical(msg, **kwargs)


class SystemMonitor:
    """Real-time monitoring of Omega system metrics."""
    
    def __init__(self, logger: OmegaLogger):
        self.logger = logger
        self.metrics = {
            'iterations': 0,
            'agency': 0.0,
            'entropy': 0.0,
            'optimization_attempts': 0,
            'successful_grafts': 0,
            'network_nodes': 0,
        }
        self.start_time = datetime.now()
    
    def record_metric(self, metric_name: str, value: float):
        """Record a system metric."""
        if metric_name in self.metrics:
            self.metrics[metric_name] = value
            self.logger.debug(f"Metric {metric_name}: {value}")
    
    def increment_metric(self, metric_name: str, value: float = 1.0):
        """Increment a counter metric."""
        if metric_name in self.metrics:
            self.metrics[metric_name] += value
    
    def get_metrics(self) -> dict:
        """Get current metrics snapshot."""
        uptime = (datetime.now() - self.start_time).total_seconds()
        return {**self.metrics, 'uptime_seconds': uptime}
    
    def log_metrics(self):
        """Log all metrics."""
        metrics = self.get_metrics()
        self.logger.info(f"System Metrics: {metrics}")
        return metrics
