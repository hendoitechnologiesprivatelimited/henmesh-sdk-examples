import importlib.util
from pathlib import Path

PY_EXAMPLES = Path(__file__).resolve().parents[1] / "python" / "examples"

def test_example_capabilities_runs(mock_client):
    path = PY_EXAMPLES / "capabilities.py"
    spec = importlib.util.spec_from_file_location("ex_capabilities", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_geometry_runs(mock_client):
    path = PY_EXAMPLES / "geometry.py"
    spec = importlib.util.spec_from_file_location("ex_geometry", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_generate_runs(mock_client):
    path = PY_EXAMPLES / "generate.py"
    spec = importlib.util.spec_from_file_location("ex_generate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)
