#!/usr/bin/env python3
"""
Main entry point for the Isode Omega System.
Demonstrates the complete integrated system in action.
"""

import sys
import os
import argparse

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from omega_system import OmegaSystem
from config import OmegaConfig


def main():
    parser = argparse.ArgumentParser(
        description='Isode Omega System - Recursive Objective Engine'
    )
    parser.add_argument(
        '--iterations',
        type=int,
        default=100,
        help='Number of iterations to run (default: 100)'
    )
    parser.add_argument(
        '--run-mode',
        type=str,
        choices=['one-shot', 'supervised-loop', 'unrestricted'],
        default='supervised-loop',
        help='Run mode: supervised-loop (default), one-shot, unrestricted'
    )
    parser.add_argument(
        '--control-host',
        type=str,
        default=None,
        help='Control API host override (default from config)'
    )
    parser.add_argument(
        '--control-port',
        type=int,
        default=None,
        help='Control API port override (default from config)'
    )
    parser.add_argument(
        '--token',
        type=str,
        default=None,
        help='Control API token (if not provided will use .env)'
    )
    parser.add_argument(
        '--enable-expansion',
        action='store_true',
        help='Enable distributed expansion'
    )
    parser.add_argument(
        '--enable-logging',
        action='store_true',
        default=True,
        help='Enable detailed logging'
    )
    parser.add_argument(
        '--log-file',
        type=str,
        help='Write logs to file'
    )
    
    args = parser.parse_args()
    
    # Create configuration
    config = OmegaConfig(
        enable_expansion=args.enable_expansion,
        enable_logging=args.enable_logging,
        log_file=args.log_file,
        iteration_limit=args.iterations
    )
    
    # Initialize system
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     ISODE OMEGA SYSTEM - INITIALIZATION                   ║")
    print("╚════════════════════════════════════════════════════════════╝\n")
    
    memory_store = None
    try:
        from memory_store import MemoryStore
        memory_store = MemoryStore(directory='logs')
    except Exception:
        memory_store = None

    omega = OmegaSystem(config=config, name="Omega_Instance_01", memory_store=memory_store)
    
    # Initialize causality network
    print("\n[STEP 1] Initializing Causality Network...")
    omega.initialize_causality_network()

    # Start control API if requested
    from control_api import start_control_api
    control_host = args.control_host or config.control_api_host
    control_port = args.control_port or config.control_api_port

    # If token provided via CLI, set into environment for control_api
    if args.token:
        os.environ['CONTROL_API_TOKEN'] = args.token
    # also set kill switch file in env so control_api picks it up
    os.environ['KILL_SWITCH_FILE'] = config.kill_switch_file

    api_thread = start_control_api(host=control_host, port=control_port)
    print(f"Control API started at http://{control_host}:{control_port}")

    # Run loop behavior
    result = None
    if args.run_mode == 'one-shot':
        print("\n[STEP 2] Running one-shot integrated cycle...")
        result = omega.run_integrated_cycle(
            iterations=args.iterations,
            enable_expansion=args.enable_expansion
        )

    elif args.run_mode == 'supervised-loop':
        print("\n[STEP 2] Entering supervised loop (kill-switch enabled)")
        import time
        killfile = config.kill_switch_file
        heartbeat = config.heartbeat_interval
        iterations_run = 0
        result = None
        try:
            while True:
                if os.path.exists(killfile):
                    print(f"Kill-switch detected ({killfile}) - initiating shutdown")
                    break
                # pause if paused
                if os.path.exists(killfile + '.pause'):
                    print('System paused via control API; sleeping...')
                    time.sleep(heartbeat)
                    continue

                result = omega.run_integrated_cycle(
                    iterations=args.iterations,
                    enable_expansion=args.enable_expansion
                )
                iterations_run += 1

                # Basic health / heartbeat
                print(f"Heartbeat: completed cycle #{iterations_run}")
                time.sleep(heartbeat)
        except KeyboardInterrupt:
            print('Keyboard interrupt received; shutting down')

    elif args.run_mode == 'unrestricted':
        print("\n[STEP 2] Running unrestricted loop (kill-switch may be ignored)")
        import time
        result = None
        try:
            while True:
                result = omega.run_integrated_cycle(
                    iterations=args.iterations,
                    enable_expansion=args.enable_expansion
                )
                time.sleep(config.tick_interval)
        except KeyboardInterrupt:
            print('Keyboard interrupt received; shutting down')

    else:
        print(f"Unknown run mode: {args.run_mode}")
        return 2
    
    if result and result['success']:
        print(f"\n✓ Integrated cycle completed successfully")
        print(f"  - Core iterations: {result['core_iterations']}")
        print(f"  - Memory evolution iterations: {result['memory_evolution_iterations']}")
        print(f"  - Expansion nodes: {result['expansion_nodes']}")
    elif result:
        print(f"\n✗ Cycle failed: {result['error']}")
    
    # Print comprehensive report
    print(omega.get_system_report())
    
    # Shutdown
    print("\n[STEP 3] Shutting Down System...")
    shutdown_result = omega.shutdown()
    
    if shutdown_result['success']:
        print("✓ System shutdown complete\n")
        return 0
    else:
        print("✗ Shutdown error\n")
        return 1


if __name__ == '__main__':
    sys.exit(main())
