import os
import tempfile
from memory_store import MemoryStore

def test_save_and_list_traces():
    tmpdir = tempfile.mkdtemp()
    ms = MemoryStore(directory=tmpdir)
    trace = {'test': True}
    path = ms.save_decision_trace(trace)
    assert os.path.exists(path)
    listed = ms.list_traces()
    assert len(listed) >= 1
    loaded = ms.load_trace(path)
    assert loaded['test'] is True
