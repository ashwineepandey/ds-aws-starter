"""
Utilities for logging and timing/profiling.

This module provides:
1. A configured logger that outputs to stdout (ideal for notebooks).
2. A timing decorator and registry to profile code execution.
"""

import functools
import logging
import sys
import time
from collections import defaultdict
from typing import Any, Callable, Dict, Optional

# --- Logging ---

def get_logger(name: str = "ds_project") -> logging.Logger:
    """
    Get a configured logger.
    
    This ensures that logs are displayed in notebooks and standard output
    without duplicate handlers.
    
    Parameters
    ----------
    name : str
        Name of the logger
        
    Returns
    -------
    logging.Logger
        Configured logger
    """
    logger = logging.getLogger(name)
    
    # If the logger already has handlers, assume it's configured
    if logger.hasHandlers():
        return logger
        
    # Set default level
    logger.setLevel(logging.INFO)
    
    # Create stream handler (stdout)
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)
    
    # Create formatter
    # Simple format for notebooks: "Time - Level - Message"
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )
    handler.setFormatter(formatter)
    
    # Add handler
    logger.addHandler(handler)
    
    # Prevent propagation to avoid duplicate logs in some environments
    logger.propagate = False
    
    return logger

# Default logger instance
logger = get_logger()

# --- Timing ---

class TimerStats:
    """Registry to store timing statistics for profiling."""
    _stats: Dict[str, list] = defaultdict(list)
    
    @classmethod
    def add(cls, name: str, duration: float):
        """Record a timing measurement."""
        cls._stats[name].append(duration)
        
    @classmethod
    def get_profile(cls) -> Dict[str, Dict[str, float]]:
        """
        Get summarized timing profile.
        
        Returns
        -------
        dict
            Dictionary mapping function names to stats (count, total, avg, min, max)
        """
        profile = {}
        for name, times in cls._stats.items():
            count = len(times)
            total_time = sum(times)
            avg_time = total_time / count if count > 0 else 0
            profile[name] = {
                'count': count,
                'total_time': total_time,
                'avg_time': avg_time,
                'min_time': min(times),
                'max_time': max(times)
            }
        # Sort by total time descending
        return dict(sorted(profile.items(), key=lambda x: x[1]['total_time'], reverse=True))
    
    @classmethod
    def print_profile(cls):
        """Print formatted timing profile table to the logger."""
        profile = cls.get_profile()
        if not profile:
            logger.info("No timing stats collected.")
            return
            
        logger.info("\n=== Execution Time Profile ===")
        # Header
        logger.info(f"{'Function':<40} | {'Count':<8} | {'Total (s)':<12} | {'Avg (s)':<12}")
        logger.info("-" * 80)
        
        # Rows
        for name, stats in profile.items():
            logger.info(
                f"{name:<40} | {stats['count']:<8} | "
                f"{stats['total_time']:<12.4f} | {stats['avg_time']:<12.4f}"
            )
        logger.info("=" * 80)
        
    @classmethod
    def clear(cls):
        """Clear all timing stats."""
        cls._stats.clear()

def timeit(func: Optional[Callable] = None, name: Optional[str] = None):
    """
    Decorator to measure execution time of a function.
    
    Records execution stats to TimerStats. Use TimerStats.print_profile() to view.
    
    Usage:
        @timeit
        def my_func(): ...
        
        @timeit(name="Custom Name")
        def my_func(): ...
    """
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            # Resolve name
            func_name = name or fn.__qualname__
            
            start_time = time.time()
            try:
                result = fn(*args, **kwargs)
                return result
            finally:
                end_time = time.time()
                duration = end_time - start_time
                TimerStats.add(func_name, duration)
        return wrapper

    if func is None:
        return decorator
    else:
        return decorator(func)

# Alias for easy access
print_timing_profile = TimerStats.print_profile
