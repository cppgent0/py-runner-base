from src.py_runner_base.svc import svc


# --------------------
class Task3:
    # --------------------
    def __init__(self):
        self._base = None

    # --------------------
    def register(self, runner_base):
        runner_base.add_cmd('task3', self._run, 'run task3')

    # --------------------
    def _run(self):
        errs = 0
        svc.log.line('running Task3')
        return errs
