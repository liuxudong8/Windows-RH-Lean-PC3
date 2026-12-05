from pathlib import Path

B = Path(r"C:\proj2\_rh14_zeroside")
draft = (B / "_20_draft.md").read_text(encoding="utf-8")
rows = (B / "_20_appendix.md").read_text(encoding="utf-8").strip()
out = draft.replace("<!--APPENDIX-->", rows)
assert "<!--APPENDIX-->" not in out
dst = B / "20_形状改动下游实测_245文件3根错54倍级联.md"
dst.write_text(out, encoding="utf-8", newline="\n")
print("wrote", dst, dst.stat().st_size, "bytes")
print("rows in appendix:", rows.count("\n") + 1)
