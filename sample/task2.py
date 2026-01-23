from .svc import svc


# --------------------
class Task2:
    # --------------------
    def __init__(self):
        self._runner = None

    # --------------------
    def register(self, runner):
        self._runner = runner
        self._runner.add_cmd('task2a', self._run_step_a, 'run task2 step-a')
        self._runner.add_cmd('task2b', self._run_step_b, 'run task2 step-b', prereqs=['task2a'])

    # --------------------
    def _run_step_a(self):
        errs = 0
        svc.log.line('running Task2 step-a')
        return errs

    # --------------------
    def _run_step_b(self):
        errs = 0
        svc.log.line('running Task2 step-b')
        return errs
