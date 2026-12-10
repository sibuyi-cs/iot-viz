import importlib.util

spec = importlib.util.spec_from_file_location(
    "fig", r"C:\Users\student\Desktop\IoT-viz\scripts\fill_missing_docx_figures.py"
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
paths = mod.build_all()
for title, path in paths.items():
    if title.startswith("Figure 7."):
        print(title)
        print(path)
