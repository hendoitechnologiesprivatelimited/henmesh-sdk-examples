# henmesh-sdk-examples

Official public examples for the **HENMESH** SDK — mesh generation, quality assessment and independence screening.

- Python: pip install henmesh==0.1.2
- JavaScript / TypeScript: 
pm install @hendoi/henmesh@0.1.8
- Product: [henmesh.hendoi.com](https://henmesh.hendoi.com)
- API docs: [api.hendoi.com](https://api.hendoi.com)

## Create an account and API key

1. Register / sign in at [hendoi.com/login](https://hendoi.com/login)
2. Open the HENMESH console → Developers
3. Create an API key (hmk_…) and set HENMESH_API_KEY in a local .env (from .env.example)
4. Track spend with Client().usage() — respect plan compute credits

Never commit real keys. Live calls consume subscription usage meters.

## Screening disclaimer

Examples are for **early design screening** and SDK integration only. They are **not**
certification-grade CFD, FEA, or loads analysis. Read payload Trust / HOLD signals
(holdCodes, decisionGate) before design decisions.

## Numbered Python starters

| Script | Level | Verified method |
|--------|-------|-----------------|
| python/01_airfoil_mesh.py | Beginner | mesh_2d_airfoil |
| python/02_section_mesh.py | Beginner | mesh_2d_section |
| python/03_mesh_quality.py | Intermediate | mesh_2d_quality |
| python/04_independence_study.py | Intermediate | mesh_2d_independence |
| python/05_wing_mesh.py | Advanced | mesh_3d_wing |

Additional method demos live under python/examples/, javascript/examples/, and 	ypescript/examples/.

## Layout

| Path | Purpose |
|------|---------|
| python/ | Numbered starters + examples/ + 
equirements.txt |
| javascript/ | ESM .mjs samples |
| 	ypescript/ | TypeScript samples |
| 
otebooks/ | Jupyter research / teaching notebooks |
| datasets/ | Sample engineering inputs |
| 
esults/ | Local JSON/CSV/plots (gitignored except README) |
| 	ests/ | Offline pytest (mocked HTTP) |
| docs/ | Getting started, authentication, troubleshooting |

## Verified Python surface used here

create_project, mesh_2d_airfoil, mesh_2d_section, mesh_2d_quality, mesh_2d_independence, mesh_3d_wing, cad_formats, usage

## Live vs offline

- Default pytest uses **offline mocks** (no API key).
- Live runs: .env with HENMESH_API_KEY, then LIVE_API=1 only when you intend to spend credits.

## Quick start

`ash
cd python
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python 01_airfoil_mesh.py
`

## License

Example code is MIT-licensed (see LICENSE). HENDOI product software, solvers, and APIs
remain proprietary. Examples demonstrate public SDK clients only.

## HENDOI TECHNOLOGIES PRIVATE LIMITED

| | |
|---|---|
| **Company** | HENDOI TECHNOLOGIES PRIVATE LIMITED |
| **Website** | https://hendoi.com |
| **API docs** | https://api.hendoi.com |
| **Support** | support@hendoi.com |
| **Phone / WhatsApp** | +91-9677261485 |
