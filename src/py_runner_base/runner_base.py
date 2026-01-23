import inspect
import sys

from falcon_logger import FalconLogger

from .cmd_map import CmdMap
from .constants import Constants
from .svc import svc


# -------------------
## parent class for toolbox, holds all commands and common data
class RunnerBase(CmdMap):
    # -------------------
    def __init__(self):
        super().__init__()
        self._cmds = []
        self._args = []
        self._dry_run = False

    # -------------------
    def init_runner_base(self, logger=None):
        if logger is None:
            svc.log = FalconLogger(mode='immediate')
            svc.log.set_format('prefix')
        else:
            svc.log = logger
        # uncomment to test log setup
        # print(f'runner: svc.whoami: {svc.whoami} {svc.log}')

    # -------------------
    def register(self, new_tasks):
        if isinstance(new_tasks, (tuple, list)):
            for clazz in new_tasks:
                self._register_task(clazz)
        elif inspect.isclass(new_tasks):
            self._register_task(new_tasks)
        else:
            raise TypeError(f'register expects a tuple or list or a single class, actual: {type(new_tasks)}')

    # -------------------
    def _register_task(self, clazz):
        try:
            inst = clazz()
        except TypeError as excp:
            svc.log.err(f'failed to instantiate class: {clazz.__name__}')
            svc.log.exception(excp)
            return

        if not hasattr(inst, 'register'):
            svc.log.err(f'task class is missing function register(): {inst.__class__.__name__}')
            return

        # It exists, but is it a function?
        if not callable(inst.register):
            svc.log.err(f'task class register() is not callable: {inst.__class__.__name__}')
            return

        inst.register(self)

    # -------------------
    def run_all(self):
        self._add_prereqs()

        # TODO sort the cmds in some order?
        # - sort alphabetically
        # - sort by some other value; how to add this to the cmd list?

        # svc.log.dbg(f'cmds: {self._cmds}')
        for cmd in self._cmds:
            # svc.log.dbg(f'curr_cmd: {cmd}')
            self.run_cmd(cmd)

    # -------------------
    def _add_prereqs(self):
        errs = 0
        new_cmds = []
        for cmd in self._cmds:
            new_cmds.append(cmd)
            errs += self._add_prereqs_for(cmd, new_cmds)

        if errs != 0:
            raise ValueError('missing prereq(s). Add those commands')

        # svc.log.dbg(f'add_prereqs: new_cmds: {new_cmds}')
        self._cmds = new_cmds

    # -------------------
    def _add_prereqs_for(self, cmd, new_cmds):
        errs = 0
        prereqs = self.get_prereqs(cmd)
        if prereqs is None:
            return errs

        # svc.log.dbg(f'add_prereqs: prereqs: {prereqs}')

        if isinstance(prereqs, str):
            prereqs = [prereqs]
        for prereq in prereqs:
            # svc.log.dbg(f'add_prereqs: prereq: {prereq}')
            if not self.is_registered(prereq):
                errs += 1
                # TODO check if there is a case where the user wants the ability to specify a future cmd
                svc.log.err(f'prereq is not registered yet: {prereq}')
                continue

            # if it's missing, so add it
            if prereq not in new_cmds:
                new_cmds.insert(0, prereq)
                self._add_prereqs_for(prereq, new_cmds)

        return errs

    # -------------------
    ## run the given command
    #
    # @param name   the cmd name
    # @return errs
    def run_cmd(self, name):
        errs = 0
        # TODO make the pfx a param to this class
        if not self.check_valid_cmd('toolbox', name):
            errs += 1
            return errs

        if self.dry_run:
            svc.log.line(f'dry_run cmd: {name}')
        else:
            fn = self.get_fn(name)
            errs += fn()
        return errs

    # --------------------
    @property
    def cmds(self):
        return self._cmds

    # --------------------
    @property
    def args(self):
        return self._args

    # --------------------
    @property
    def dry_run(self):
        return self._dry_run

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

            if self.is_registered(arg):
                self._cmds.append(arg)
                continue

            ok = self.handle_unknown_arg(arg)
            if not ok:
                show_err_msg = True
                break

        # uncomment to debug
        # show_err_msg = True
        # svc.log.dbg(f'sys.argv: {sys.argv}')
        # svc.log.dbg(f'cmds    : {self._cmds}')
        # svc.log.dbg(f'args    : {self._args}')

        if show_err_msg:
            self.report_err_msg()

        # svc.log.dbg(f'args: {self._args}')
        return ok

    # -------------------
    def handle_unknown_arg(self, _arg):
        # default, just ignore it
        return False

    # -------------------
    def report_err_msg(self):
        svc.log.line(f'py-runner-base: v{Constants.version}')
        svc.log.line('Choose one of these:')
        self.print_help(prefix='        ')

    # -------------------
    def nothing_chosen(self):
        return not self.cmds
