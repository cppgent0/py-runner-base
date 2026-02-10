from src.py_runner_base.runner_base import RunnerBase

from .svc import svc


# -------------------
class ToolboxRunner(RunnerBase):
    # -------------------
    def __init__(self):
        super().__init__()
        # initialize and share the same logger
        self.init_runner_base(svc.log)
        # uncomment to test log setup
        # print(f'sample: svc.whoami: {svc.whoami}  {svc.log}')

    # -------------------
    def handle_unknown_arg(self, arg):
        # TODO handle difference between cmd and an arg
        # not a recognized command/task/step so assume it is an arg
        self._args.append(arg)
        return True

    # -------------------
    def check(self):
        if self.nothing_chosen():
            svc.rc += 1
            svc.log.warn('no command chosen, nothing to do')
            self.report_err_msg()
