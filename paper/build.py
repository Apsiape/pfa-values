"""Fresh pdflatex build; reject warnings, unresolved references and box defects.

Run as: python build.py [--build-dir NEW_OR_EMPTY_DIRECTORY]
Requires Python 3 and pdflatex. Runs pdflatex three times on main.tex, without BibTeX and
without shell escape, in a separate build directory, and copies the clean PDF to main.pdf.
"""
from pathlib import Path
import argparse, re, shutil, subprocess, sys, tempfile

p = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--build-dir', default=None, help='new or empty build directory; default: a new system temporary directory')
a = parser.parse_args()
b = (p / a.build_dir).resolve() if a.build_dir else Path(tempfile.mkdtemp(prefix='pfa-values-build-')).resolve()
if b == p:
    parser.error('build directory must differ from the paper source directory')
if b.exists() and any(b.iterdir()):
    parser.error('build directory must be new or empty')
b.mkdir(parents=True, exist_ok=True)
tex = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error',
       '-output-directory=' + str(b), 'main.tex']
for i in range(1, 4):
    r = subprocess.run(tex, cwd=p, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, encoding='utf-8', errors='replace')
    (b / ('pdflatex-%d.stdout' % i)).write_text(r.stdout, encoding='utf-8', newline='\n')
    if r.returncode:
        print(r.stdout[-8000:])
        sys.exit(r.returncode)
log = (b / 'main.log').read_text(encoding='utf-8', errors='replace')
bad = [l for l in log.splitlines()
       if re.search(r'Warning:|Overfull|Underfull|undefined references|undefined citations|ignored error', l, re.I)]
if bad:
    print('FINAL BUILD ISSUES:\n' + '\n'.join(bad))
    sys.exit(2)
pages = re.findall(r'Output written on .*?\((\d+) pages', log.replace('\n', ''))
shutil.copy2(b / 'main.pdf', p / 'main.pdf')
print('Clean pdflatex build (%s pages); zero warnings, unresolved references, overfull or underfull boxes.'
      % (pages[-1] if pages else '?'))
