"""Bundle access trace (on PYTHONPATH via run_all.sh). If $BUNDLE_TRACE is set, every file open whose path starts with
/workspace (the lab box) and lies OUTSIDE this bundle is appended to $BUNDLE_TRACE. A self-contained run must log zero.
Also relocates '/workspace/lab' -> $BUNDLE_LAB_ROOT in memory for Python source imported from under $BUNDLE_LAB_ROOT
(none of this project's modules needs it today; kept for safety). Nothing on disk changes."""
import os, sys
ROOT = os.environ.get('BUNDLE_LAB_ROOT')
if ROOT:
    import importlib.machinery as _M
    ROOT = os.path.abspath(ROOT); _OLD, _NEW = b'/workspace/lab', ROOT.encode()
    _s2c = _M.SourceFileLoader.source_to_code; _gc = _M.SourceFileLoader.get_code
    def _get_code(self, fullname):
        path = self.get_filename(fullname)
        if os.path.abspath(path).startswith(ROOT + os.sep): return _s2c(self, self.get_data(path).replace(_OLD, _NEW), path)
        return _gc(self, fullname)
    _M.SourceFileLoader.get_code = _get_code; sys.dont_write_bytecode = True
TRACE = os.environ.get('BUNDLE_TRACE')
if TRACE:
    _BUNDLE = os.path.dirname(ROOT) if ROOT else '/nonexistent'
    def _hook(ev, args):
        if ev == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.path.abspath(os.fsdecode(args[0]))
            if p.startswith('/workspace') and not p.startswith(_BUNDLE + os.sep) and not p.startswith(TRACE):
                with open(TRACE, 'a') as f: f.write(f'{os.getpid()} {p}\n')
    sys.addaudithook(_hook)
