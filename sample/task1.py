from .svc import svc


# --------------------
class Task1:
    # --------------------
    def __init__(self):
        self._runner = None

    # --------------------
    def register(self, runner):
        self._runner = runner
        self._runner.add_cmd('task1', self._run, 'run task1')

    # --------------------
    def _run(self):
        errs = 0
        svc.log.line(f'running Task1 args:{self._runner.args}')
        return errs
