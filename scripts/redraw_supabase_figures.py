import importlib.util

spec = importlib.util.spec_from_file_location(
    "fig", r"C:\Users\student\Desktop\IoT-viz\scripts\fill_missing_docx_figures.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
paths = mod.build_all()
for title in (
    "Figure 9.5 — Flow showing filter then process stages",
    "Figure 9.6 — Supabase table showing the latest reading",
    "Figure 9.8 — Clean labelled production-like flow",
    "Figure 9.9 — HTTP in /api/latest flow",
):
    print(paths[title])
