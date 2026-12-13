#!/usr/bin/env python3
"""Create a deterministic preview ZIP of this folder (Python 3.10+).

Usage: python3 CREATE_REPRODUCIBLE_ZIP.py [output.zip]
Paths are sorted, timestamps are fixed to the ZIP epoch, and POSIX executable
bits are preserved. Byte-identical compression requires the same Python/zlib.
The output must be outside the package folder. This script does not install or
execute the game and does not verify legal/QA status.
"""
from pathlib import Path
import hashlib, os, stat, sys, zipfile

root=Path(__file__).resolve().parent
out=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else root.parent/(root.name+'.zip')
if out==root or root in out.parents:raise SystemExit('Output must be outside the package folder.')
forbidden={'.git','node_modules','.venv','.cache','__pycache__','dist','coverage','build'}
files=sorted((p for p in root.rglob('*') if p.is_file()),key=lambda p:p.relative_to(root).as_posix())
for p in files:
 if p.is_symlink() or any(part in forbidden for part in p.relative_to(root).parts):raise SystemExit(f'Excluded path: {p}')
out.parent.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in files:
  rel=f'{root.name}/{p.relative_to(root).as_posix()}'
  info=zipfile.ZipInfo(rel,(1980,1,1,0,0,0));info.create_system=3
  mode=0o755 if p.stat().st_mode & stat.S_IXUSR else 0o644
  info.external_attr=(stat.S_IFREG|mode)<<16;info.compress_type=zipfile.ZIP_DEFLATED
  z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
print(f'{out}  {out.stat().st_size} bytes  SHA-256 {hashlib.sha256(out.read_bytes()).hexdigest()}')
