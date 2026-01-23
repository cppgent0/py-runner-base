from .svc import svc


# --------------------
class Task3:
    # --------------------
    def __init__(self):
        self._runner = None

    # --------------------
    def register(self, runner):
        self._runner = runner
        self._runner.add_cmd('task3', self._run, 'run task3', prereqs='task2b')

    # --------------------
    def _run(self):
        errs = 0
        svc.log.line('running Task3')
        return errs
