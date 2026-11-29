import argparse, json, sys
from copy import deepcopy
from pathlib import Path

def scrub(notebook, clear_outputs=True, strip_metadata=False):
    if not isinstance(notebook,dict) or not isinstance(notebook.get('cells'),list): raise ValueError('Not a valid notebook: cells array is missing.')
    result=deepcopy(notebook); changed=0
    for cell in result['cells']:
        if not isinstance(cell,dict): raise ValueError('Notebook contains a malformed cell.')
        if clear_outputs and cell.get('cell_type')=='code':
            if cell.get('outputs') or cell.get('execution_count') is not None: changed+=1
            cell['outputs']=[]; cell['execution_count']=None
        if strip_metadata:
            meta=cell.get('metadata')
            if isinstance(meta,dict):
                for key in ('widgets','execution','collapsed','scrolled'):
                    if key in meta: del meta[key]; changed+=1
    if strip_metadata and isinstance(result.get('metadata'),dict):
        result['metadata'].pop('widgets',None)
    return result,changed

def main(argv=None):
    ap=argparse.ArgumentParser(description='Clean notebook outputs and execution metadata. Writes only when --write is supplied.')
    ap.add_argument('notebook',nargs='?'); ap.add_argument('-o','--output'); ap.add_argument('--clear-outputs',action='store_true',default=True); ap.add_argument('--strip-metadata',action='store_true'); ap.add_argument('--write',action='store_true'); ap.add_argument('--force',action='store_true'); ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args(argv)
    if a.self_test:
        import unittest; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.discover('tests')); return 0 if r.wasSuccessful() else 1
    if not a.notebook: ap.error('provide a notebook file')
    try:
        source=Path(a.notebook); data=json.loads(source.read_text(encoding='utf-8')); clean,count=scrub(data,True,a.strip_metadata)
    except (OSError,UnicodeError,json.JSONDecodeError,ValueError) as e: print(f'error: {e}',file=sys.stderr); return 2
    output=Path(a.output) if a.output else source.with_name(source.stem+'-clean.ipynb')
    print(f'Would update {count} notebook elements -> {output}')
    if not a.write: print('Dry run only. Add --write to create the cleaned copy.'); return 0
    if output.exists() and not a.force: print('error: output exists; use --force to replace it.',file=sys.stderr); return 2
    output.write_text(json.dumps(clean,ensure_ascii=False,indent=1)+'\n',encoding='utf-8'); return 0
if __name__=='__main__': raise SystemExit(main())
