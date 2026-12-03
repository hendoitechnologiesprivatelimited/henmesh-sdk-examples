import importlib.util
from pathlib import Path

PY_EXAMPLES = Path(__file__).resolve().parents[1] / "python" / "examples"

def test_example_create_project_runs(mock_client):
    path = PY_EXAMPLES / "create_project.py"
    spec = importlib.util.spec_from_file_location("ex_create_project", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_mesh_2d_airfoil_runs(mock_client):
    path = PY_EXAMPLES / "mesh_2d_airfoil.py"
    spec = importlib.util.spec_from_file_location("ex_mesh_2d_airfoil", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)

def test_example_mesh_2d_section_runs(mock_client):
    path = PY_EXAMPLES / "mesh_2d_section.py"
    spec = importlib.util.spec_from_file_location("ex_mesh_2d_section", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    out = mod.main()
    assert isinstance(out, dict)
