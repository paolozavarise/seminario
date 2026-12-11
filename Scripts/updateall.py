import argparse
import importlib
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
from importlib import metadata
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PYTHON_DIR = (SCRIPT_DIR / ".." / "Python").resolve()
PYTHON_EXE = PYTHON_DIR / "python.exe"
SCRIPTS_BIN_DIR = PYTHON_DIR / "Scripts"
KERNEL_JSON = PYTHON_DIR / "share" / "jupyter" / "kernels" / "python3" / "kernel.json"

_EXE_SHEBANG_RE = re.compile(
  rb'^(?:"([^"]*?pythonw?\.exe)"|([^\r\n]*?pythonw?\.exe))([ \t].*)?$',
  re.IGNORECASE,
)


def _isolated_env():
  env = {
    k: v
    for k, v in os.environ.items()
    if not k.upper().startswith("PYTHON")
    and k.upper() not in {"PIP_USER", "PIP_TARGET", "PIP_PREFIX"}
  }
  path_entries = [str(PYTHON_DIR), str(SCRIPTS_BIN_DIR)]
  sys_root = os.environ.get("SystemRoot") or os.environ.get("WINDIR") or ""
  if sys_root:
    path_entries.extend([
      os.path.join(sys_root, "system32"),
      sys_root,
      os.path.join(sys_root, "System32", "Wbem"),
      os.path.join(sys_root, "System32", "WindowsPowerShell", "v1.0"),
    ])
  env["PATH"] = os.pathsep.join(path_entries)
  return env


def _ensure_target_python():
  if not PYTHON_EXE.is_file():
    sys.exit(f"Errore: Python non trovato in {PYTHON_EXE}")
  try:
    same_interpreter = os.path.samefile(sys.executable, PYTHON_EXE)
  except OSError:
    same_interpreter = Path(sys.executable).resolve() == PYTHON_EXE
  if not same_interpreter:
    result = subprocess.run(
      [str(PYTHON_EXE), "-I", "-B", str(Path(__file__).resolve()), *sys.argv[1:]],
      env=_isolated_env(),
    )
    sys.exit(result.returncode)


def _make_exe_launcher_portable(path, dry_run=False):
  data = path.read_bytes()
  eocd_idx = data.rfind(b"PK\x05\x06")
  if eocd_idx == -1 or eocd_idx + 22 > len(data):
    return False
  cd_size, cd_offset = struct.unpack_from("<II", data, eocd_idx + 12)
  zip_start = eocd_idx - cd_size - cd_offset
  if (
    zip_start <= 2
    or data[zip_start:zip_start + 4] != b"PK\x03\x04"
    or data[zip_start - 1:zip_start] != b"\n"
  ):
    return False
  shebang_start = data.rfind(b"#!", max(0, zip_start - 4096), zip_start)
  if shebang_start == -1 or b"\n" in data[shebang_start:zip_start - 1]:
    return False
  shebang = data[shebang_start:zip_start]
  shebang_line = shebang[2:].rstrip(b"\r\n")
  if b"<launcher_dir>" in shebang_line:
    return False
  match = _EXE_SHEBANG_RE.match(shebang_line)
  if not match:
    return False
  exe_path = (match.group(1) or match.group(2)).lower()
  args = match.group(3) or b""
  target_name = b"pythonw.exe" if exe_path.endswith(b"pythonw.exe") else b"python.exe"
  new_shebang = b"#!<launcher_dir>\\..\\" + target_name + args + b"\n"
  if new_shebang == shebang:
    return False
  if not dry_run:
    path.write_bytes(data[:shebang_start] + new_shebang + data[zip_start:])
  return True


def _make_text_script_portable(path, dry_run=False):
  data = path.read_bytes()
  if not data.startswith(b"#!"):
    return False
  nl = data.find(b"\n")
  if nl == -1:
    return False
  eol = b"\r\n" if nl > 0 and data[nl - 1:nl] == b"\r" else b"\n"
  first_line = data[2:nl].rstrip(b"\r")
  match = _EXE_SHEBANG_RE.match(first_line)
  if not match:
    return False
  args = match.group(3) or b""
  new_first_line = b"#!/usr/bin/env python" + args + eol
  if not dry_run:
    path.write_bytes(new_first_line + data[nl + 1:])
  return True


def fix_portable_scripts(scripts_dir, dry_run=False):
  updated = 0
  if not scripts_dir.is_dir():
    return updated
  for entry in sorted(scripts_dir.iterdir()):
    if not entry.is_file():
      continue
    if entry.suffix.lower() == ".exe":
      changed = _make_exe_launcher_portable(entry, dry_run=dry_run)
    else:
      changed = _make_text_script_portable(entry, dry_run=dry_run)
    if changed:
      updated += 1
  return updated


def fix_portable_kernelspec(kernel_json, dry_run=False):
  if not kernel_json.is_file():
    return False
  try:
    spec = json.loads(kernel_json.read_text(encoding="utf-8"))
  except (OSError, json.JSONDecodeError):
    return False
  argv = spec.get("argv")
  if (
    isinstance(argv, list)
    and argv
    and isinstance(argv[0], str)
    and os.path.isabs(argv[0])
    and Path(argv[0]).name.lower() == "python.exe"
  ):
    if not dry_run:
      spec["argv"][0] = "python"
      kernel_json.write_text(json.dumps(spec, indent=1) + "\n", encoding="utf-8")
    return True
  return False


def main():
  _ensure_target_python()

  parser = argparse.ArgumentParser(
    description="Aggiorna i pacchetti Python nell'ambiente portabile locale."
  )
  parser.add_argument(
    "--dry-run",
    action="store_true",
    help="Simula l'aggiornamento senza modificare i pacchetti installati.",
  )
  args = parser.parse_args()

  try:
    from pip._vendor.packaging.tags import parse_tag, sys_tags
  except ImportError:
    from packaging.tags import parse_tag, sys_tags

  pip_env = _isolated_env()
  pip = [str(PYTHON_EXE), "-I", "-B", "-m", "pip"]

  filecontent = subprocess.check_output(pip + ["freeze", "--all"], text=True, env=pip_env)
  filecontent = filecontent.replace("==", ">=")

  upgrade_rc = 0
  failed = []
  try:
    if filecontent.strip():
      with tempfile.TemporaryDirectory(prefix="seminario_update_") as tmpdir:
        filepath = Path(tmpdir) / "requirements.txt"
        filepath.write_text(filecontent, encoding="utf-8")
        install_cmd = pip + ["install", "-r", str(filepath), "--upgrade"]
        if args.dry_run:
          install_cmd.append("--dry-run")
        upgrade_rc = subprocess.run(install_cmd, env=pip_env).returncode

    importlib.invalidate_caches()
    version = "%d.%d" % sys.version_info[:2]
    supported = set(sys_tags())
    mismatched = {}
    for package in json.loads(
      subprocess.check_output(pip + ["list", "--format=json"], text=True, env=pip_env)
    ):
      try:
        wheel = metadata.distribution(package["name"]).read_text("WHEEL") or ""
      except metadata.PackageNotFoundError:
        continue
      tags = [line[4:].strip() for line in wheel.splitlines() if line.startswith("Tag:")]
      if tags and not any(parse_tag(tag) & supported for tag in tags):
        mismatched[package["name"] + "==" + package["version"]] = tags[0].split("-")[0]

    if mismatched:
      print(
        "Pacchetti compilati per un'altra versione di Python, da reinstallare per la "
        + version
        + ": "
        + ", ".join(requirement + " (" + tag + ")" for requirement, tag in mismatched.items()),
        flush=True,
      )
    for requirement in mismatched:
      reinstall_cmd = pip + [
        "install",
        requirement,
        "--force-reinstall",
        "--no-deps",
        "--only-binary",
        ":all:",
        "--disable-pip-version-check",
      ]
      if args.dry_run:
        reinstall_cmd.append("--dry-run")
      if subprocess.run(reinstall_cmd, env=pip_env).returncode:
        failed.append(requirement)

    if failed:
      print(
        "Non reinstallati, probabilmente manca ancora il pacchetto per Python "
        + version
        + ": "
        + ", ".join(failed)
      )
    else:
      print("Tutti i pacchetti corrispondono a Python " + version)
  finally:
    fixed_scripts = fix_portable_scripts(SCRIPTS_BIN_DIR, dry_run=args.dry_run)
    fixed_kernel = fix_portable_kernelspec(KERNEL_JSON, dry_run=args.dry_run)
    if fixed_scripts:
      verb = "Da normalizzare" if args.dry_run else "Normalizzati"
      print(f"{verb} percorsi relativi in {fixed_scripts} script di Python\\Scripts")
    if fixed_kernel:
      verb = "Da normalizzare" if args.dry_run else "Normalizzato"
      print(f"{verb} percorso relativo in kernel.json")

  return upgrade_rc


if __name__ == "__main__":
  sys.exit(main())
