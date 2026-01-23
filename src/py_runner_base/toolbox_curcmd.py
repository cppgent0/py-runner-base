import sys

from src.py_runner_base.constants import Constants
from src.py_runner_base.svc import svc


# --------------------
class ToolboxCurrentCmd:
    # --------------------
    def __init__(self, parent_base):
        super().__init__()

        self._base = parent_base
        self._cmds = []
        self._args = []
        self._dry_run = False

    # --------------------
    @property
    def cmds(self):
        return self._cmds

    # --------------------
    @property
    def args(self):
        return self._args

    # -------------------
    def get_cli_info(self):  # pylint: disable=too-many-branches, too-many-statements
        ok = True
        show_err_msg = False

        self._args = []
        for idx, arg in enumerate(sys.argv):
            if idx == 0:
                continue

            if arg == '-n':
                self._dry_run = True
                continue

            if self._base.is_registered(arg):
                self._cmds.append(arg)
                continue

            # TODO handle difference between cmd and an arg
            # not a recognized command/task/step so assume it is an arg
            self._args.append(arg)

        show_err_msg = True
        svc.log.dbg(f'sys.argv: {sys.argv}')
        svc.log.dbg(f'cmds    : {self._cmds}')
        svc.log.dbg(f'args    : {self._args}')

        # if len(sys.argv) < 2:
        #     ok = False
        #     self._cmd = ''
        #     show_err_msg = True
        #     svc.log.err('missing command, specify at least one')
        # elif len(sys.argv) >= 2:
        #     cmd = sys.argv[1]
        #     if not self._base.is_registered(cmd):
        #         ok = False
        #         show_err_msg = True
        #         svc.log.err(f'unknown command: "{cmd}"')
        #     else:
        #         self._steps.append(cmd)
        # else:
        #     # chose 2 or more values:
        #     ok = False
        #     show_err_msg = True
        #     self._steps.append(sys.argv[1])
        #     svc.log.err(f'only one command at time: "{", ".join(sys.argv[1:])}"')

        # if not self._cmds:
        #     svc.log.bug('self._cmds is not set')

        if show_err_msg:
            svc.log.line(f'py-runner-base: v{Constants.version}')
            svc.log.line('Choose one of these:')
            self._base.print_help(prefix='        ')

        # svc.log.dbg(f'args: {self._args}')
        return ok
