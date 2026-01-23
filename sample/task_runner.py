from src.py_runner_base.runner_base import RunnerBase
from .svc import svc


# -------------------
class TaskRunner(RunnerBase):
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

# # -------------------
# def get_cli_info(self):  # pylint: disable=too-many-branches, too-many-statements
#
#     show_err_msg = True
#     svc.log.dbg(f'sys.argv: {sys.argv}')
#     svc.log.dbg(f'cmds    : {self._cmds}')
#     svc.log.dbg(f'args    : {self._args}')
#
#     # if len(sys.argv) < 2:
#     #     ok = False
#     #     self._cmd = ''
#     #     show_err_msg = True
#     #     svc.log.err('missing command, specify at least one')
#     # elif len(sys.argv) >= 2:
#     #     cmd = sys.argv[1]
#     #     if not self._base.is_registered(cmd):
#     #         ok = False
#     #         show_err_msg = True
#     #         svc.log.err(f'unknown command: "{cmd}"')
#     #     else:
#     #         self._steps.append(cmd)
#     # else:
#     #     # chose 2 or more values:
#     #     ok = False
#     #     show_err_msg = True
#     #     self._steps.append(sys.argv[1])
#     #     svc.log.err(f'only one command at time: "{", ".join(sys.argv[1:])}"')
#
#     # if not self._cmds:
#     #     svc.log.bug('self._cmds is not set')
#
#     if show_err_msg:
#         svc.log.line(f'py-runner-base: v{Constants.version}')
#         svc.log.line('Choose one of these:')
#         self.print_help(prefix='        ')
#
#     # svc.log.dbg(f'args: {self._args}')
#     return ok
