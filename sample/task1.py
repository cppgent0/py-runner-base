from src.py_runner_base.svc import svc


# --------------------
class Task1:
    # --------------------
    def __init__(self):
        self._base = None

    # --------------------
    def register(self, runner_base):
        runner_base.add_cmd('task1', self._run, 'run task1')
        self._base = runner_base

    # --------------------
    def _run(self):
        errs = 0
        svc.log.line(f'running Task1 args:{self._base.curr_cmd.args}')
        return errs
