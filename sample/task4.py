from .svc import svc


# --------------------
class Task4:
    # --------------------
    def __init__(self):
        self._runner = None

    # --------------------
    def register(self, runner):
        self._runner = runner
        self._runner.add_cmd('task4', self._run, 'run task4')

    # --------------------
    def _run(self):
        errs = 0
        svc.log.line('running Task4')
        return errs
