import json
import os
from datetime import datetime
from typing import Dict, Any, List

class MemoryStore:
    """Simple file-based memory store for decision traces."""
    def __init__(self, directory: str = 'logs'):
        self.directory = directory
        os.makedirs(self.directory, exist_ok=True)

    def _trace_filename(self, prefix: str = 'omega_decision_trace') -> str:
        ts = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
        return os.path.join(self.directory, f"{prefix}_{ts}.json")

    def save_decision_trace(self, trace: Dict[str, Any]) -> str:
        path = self._trace_filename()
        with open(path, 'w') as f:
            json.dump(trace, f, indent=2)
        return path

    def list_traces(self) -> List[str]:
        files = [os.path.join(self.directory, f) for f in os.listdir(self.directory) if f.endswith('.json')]
        files.sort()
        return files

    def load_trace(self, path: str) -> Dict[str, Any]:
        with open(path, 'r') as f:
            return json.load(f)

    def backup(self, dest_dir: str):
        os.makedirs(dest_dir, exist_ok=True)
        for f in self.list_traces():
            base = os.path.basename(f)
            with open(f, 'r') as src, open(os.path.join(dest_dir, base), 'w') as dst:
                dst.write(src.read())
