import inspect
import sys
from types import SimpleNamespace

from falcon_logger import FalconLogger

from .cmd_map import CmdMap
from .constants import Constants
from .svc import svc


# -------------------
## parent class, holds all commands and common data
class RunnerBase:
    # -------------------
    ## constructor
    def __init__(self):
        super().__init__()
        ## reference to CmdMap
        self._cmd_map = CmdMap()
        ## current list of known commands
        self._cmds = []
        ## any args entered from the CLI
        self._args = SimpleNamespace()
        ## info about each arg in self._args
        self._args_info = {}

        ## whether this is a dry-run or not (set "-n" on CLI)
        self._dry_run = False
        ## prefix for various log lines
        self._pfx = 'py-runner-base'

    # -------------------
    ## returns the current return code
    # @return the current rc
    @property
    def rc(self):
        return svc.rc

    # -------------------
    ## initialize the base content
    # @param logger  (optional) defaults to FalconLogger
    # @param prefix  (optional) the prefix to use for various log lines; defaults to "py-runner-base"
    def init_runner_base(self, logger=None, prefix=None):
        if logger is None:  # pragma: no cover  UTs set the logger
            svc.log = FalconLogger(mode='immediate')
            svc.log.set_format('prefix')
        else:
            svc.log = logger
        # uncomment to test log setup
        # print(f'runner: svc.whoami: {svc.whoami} {svc.log}')

        if prefix is not None:  # pragma: no cover  UTs set the prefix
            self._pfx = prefix

    # -------------------
    ## register a command
    # @param cmd        the command name
    # @param cmd_fn     the function to invoke when this command is named
    # @param desc       help for this command
    # @param prereqs    any pre-requisite commands for this cmd
    # @param sort_idx   the sorting value/index for this cmd
    # @return None
    def add_cmd(self, cmd, cmd_fn, desc, prereqs=None, sort_idx=0):
        self._cmd_map.add_cmd(cmd, cmd_fn, desc, prereqs, sort_idx)

    # -------------------
    ## register a task class.
    # Assumes:
    #  * it is a class name, i.e. the class has not been instantiated
    #  * the class has a register() function which does the registration using add_cmd()
    #
    # @param new_clazz   a list, tuple, or string of the class(es) to register
    # @return None
    def register(self, new_clazz):
        if isinstance(new_clazz, (tuple, list)):
            for clazz in new_clazz:
                self._register_task(clazz)
        elif inspect.isclass(new_clazz):
            self._register_task(new_clazz)
        else:
            svc.rc += 1
            raise TypeError(f'register expects a tuple or list or a single class, actual: {type(new_clazz)}')

    # -------------------
    ## instantiates a class and calls register(self) on it
    #
    # @param clazz  the clazz to instantiate
    # @return None
    def _register_task(self, clazz):
        try:
            inst = clazz()
        except TypeError as excp:
            svc.log.err(f'failed to instantiate class: {clazz.__name__}')
            svc.log.exception(excp, max_lines=1)
            svc.rc += 1
            return

        if not hasattr(inst, 'register'):
            svc.log.err(f'task class is missing function register(): {inst.__class__.__name__}')
            svc.rc += 1
            return

        # It exists, but is it a function?
        if not callable(inst.register):
            svc.log.err(f'task class register() is not callable: {inst.__class__.__name__}')
            svc.rc += 1
            return

        inst.register(self)

    # -------------------
    ## run all of the commands requested by the CLI.
    # The commands are sorted according to the sort_order()
    # @return None
    def run_all(self):
        if svc.rc > 0:
            svc.log.err(f'{self._pfx}: rc={svc.rc}, cannot run')
            return svc.rc

        for cmd in self._cmd_map.sorted_cmds(self._cmds):
            # svc.log.dbg(f'curr_cmd: {cmd}')
            # TODO add a mode to end if run_cmd returns non-zero
            svc.rc += self.run_cmd(cmd)
        return svc.rc

    # -------------------
    ## run the given command
    #
    # @param cmd_name   the cmd name
    # @return errs
    def run_cmd(self, cmd_name):
        # don't use svc.rc in this function
        # the caller's functions will run to completion
        errs = 0
        if not self._cmd_map.check_valid_cmd(self._pfx, cmd_name):
            errs += 1
            return errs

        if self._dry_run:
            svc.log.line(f'dry_run cmd: {cmd_name}')
        else:
            fn = self._cmd_map.get_fn(cmd_name)
            errs += fn()
        return errs

    # -------------------
    ## adds any prerequisite cmds specified by the registered command.
    # The cmds property will return the new set of commands
    # @return None.
    def _add_prereqs(self):
        errs = 0
        new_cmds = []
        for cmd in self._cmds:
            if cmd not in new_cmds:
                new_cmds.append(cmd)
            errs += self._add_prereqs_for(cmd, new_cmds)

        if errs != 0:
            raise ValueError('missing prereq(s). Add those commands')

        # svc.log.dbg(f'add_prereqs: new_cmds: {new_cmds}')
        self._cmds = new_cmds

    # -------------------
    ## add any prereqs for the given command
    #
    # @param cmd      the cmd name to check
    # @param new_cmds the new set of commands formed with any additional prereqs
    # @return 0 if no errors, others a non-zero to indicate a problem occurred
    def _add_prereqs_for(self, cmd, new_cmds):
        errs = 0
        prereqs = self._cmd_map.get_prereqs(cmd)
        if prereqs is None:
            return errs

        # svc.log.dbg(f'add_prereqs: prereqs: {prereqs}')

        if isinstance(prereqs, str):
            prereqs = [prereqs]
        for prereq in prereqs:
            # svc.log.dbg(f'add_prereqs: prereq: {prereq}')
            if not self._cmd_map.is_registered(prereq):
                errs += 1
                # TODO check if there is a case where the user wants the ability to specify a future cmd
                svc.log.err(f'prereq is not registered: {prereq}')
                svc.rc += 1
                continue

            # it's missing, so add it
            if prereq not in new_cmds:
                new_cmds.insert(0, prereq)
                self._add_prereqs_for(prereq, new_cmds)

        return errs

    # --------------------
    ## returns the chosen sort order (see the setter)
    # @return the chosen sort order
    @property
    def sort_order(self):
        return self._cmd_map.sort_order

    # --------------------
    ## set the sort order:
    #   * 'created' - (default) run as created via register()
    #   * 'entered' - run as entered
    #   * 'alpha'   - sort alphabetically
    #   * 'index'   - sort by index
    #
    # @param new_sort_order  the new sort_order to set
    # @return None
    @sort_order.setter
    def sort_order(self, new_sort_order):
        self._cmd_map.sort_order = new_sort_order

    # --------------------
    ## returns the current set of commands that will be run
    # @return the current set of commands
    @property
    def cmds(self):
        return self._cmds

    # --------------------
    ## returns if this a dry run. see "-n" CLI arg.
    # @return if this is a dry run
    @property
    def dry_run(self):
        return self._dry_run

    # -------------------
    ## delete the given command from the list of commands to run
    # @param cmd_name  the cmd to remove
    # @return None
    def delete_cmd(self, cmd_name):
        self._cmds.remove(cmd_name)

    # -------------------
    ## reports the list of registered commands
    # @return None
    def report_err_msg(self):
        svc.log.line(f'{self._pfx}: v{Constants.version}')
        svc.log.line('Choose one of these:')
        self._cmd_map.print_help(prefix='        ')

    # -------------------
    ## returns True if the cmd list from the CLI is empty, False otherwise
    # @return if there are any commands to execute
    def nothing_chosen(self):
        return not self.cmds

    # === args related

    # --------------------
    ## returns the current set of CLI args
    # @return the current set of CLI args
    @property
    def args(self):
        return self._args

    # --------------------
    ## check if the arg was given on the command line
    # @param arg  the arg to check
    # @return True if the arg was present on the command line, False otherwise
    def is_given(self, arg):
        return self._args_info[arg]['given']

    # --------------------
    ## add an arg to the list of valid arguments for the given command
    # @param type_str    the type of the arg; accepts bool, int, float, str
    # @param cmd         the command this arg is for
    # @param arg         the full argument name e.g. "--some-arg"
    # @param default     the default value to use for this argument
    # @return None
    def _add_arg(self, type_str, cmd, arg, default):
        arg_name = arg.lstrip('-').replace('-', '_')
        if arg not in self._args_info:
            self._args_info[arg] = {
                'arg_name': arg_name,
                'default': default,
                'cmds': [],
                'type': type_str,
                'given': False,
            }
        self._args_info[arg]['cmds'].append(cmd)

        if not hasattr(self._args, arg_name):
            setattr(self._args, arg_name, default)

    # --------------------
    ## add a boolean arg to the list of valid arguments for the given command
    # @param cmd         the command this arg is for
    # @param arg         the full argument name e.g. "--some-arg"
    # @param default     the default value to use for this argument; if not given defaults to False
    # @return None
    def add_bool_arg(self, cmd, arg, default=False):
        self._add_arg('bool', cmd, arg, default)

    # --------------------
    ## add an int arg to the list of valid arguments for the given command
    # @param cmd         the command this arg is for
    # @param arg         the full argument name e.g. "--some-arg"
    # @param default     the default value to use for this argument; if not given defaults to 0
    # @return None
    def add_int_arg(self, cmd, arg, default=0):
        self._add_arg('int', cmd, arg, int(default))

    # --------------------
    ## add a float arg to the list of valid arguments for the given command
    # @param cmd         the command this arg is for
    # @param arg         the full argument name e.g. "--some-arg"
    # @param default     the default value to use for this argument; if not given defaults to 0.0
    # @return None
    def add_float_arg(self, cmd, arg, default=0.0):
        self._add_arg('float', cmd, arg, float(default))

    # --------------------
    ## add a str arg to the list of valid arguments for the given command
    # @param cmd         the command this arg is for
    # @param arg         the full argument name e.g. "--some-arg"
    # @param default     the default value to use for this argument; if not given defaults to "" (empty string)
    # @return None
    def add_str_arg(self, cmd, arg, default=''):
        self._add_arg('str', cmd, arg, str(default))

    # -------------------
    ## get commands and args from the command line
    # @return None
    def get_cli_info(self):
        show_err_msg = False

        args_so_far = []
        curr_cmd = None
        curr_arg = None
        for idx, arg in enumerate(sys.argv):
            if idx == 0:
                continue

            if arg == '-n':
                self._dry_run = True
                continue

            if self._cmd_map.is_registered(arg):
                self._cmds.append(arg)
                curr_cmd = arg
                curr_arg = None
                continue

            # svc.log.dbg(f'get_cli_info: {arg} _args:{self._args}')
            is_arg, curr_arg = self._is_an_arg(arg, curr_cmd, curr_arg, args_so_far)
            if is_arg:
                self._args_info[arg]['given'] = True
                continue

            # handle --int1 23  i.e. 2 args for one attr
            # svc.log.dbg(f'check2 arg:{arg} curr_arg:{curr_arg}')
            if self._is_2nd_value(arg, curr_arg):
                continue

            # at this point: the cmd or arg is unknown
            ok = self.handle_unknown_arg(arg)
            if not ok:
                show_err_msg = True
                svc.rc += 1
                break

        # uncomment to debug
        # show_err_msg = True
        # svc.log.dbg(f'sys.argv: {sys.argv}')
        # svc.log.dbg(f'cmds    : {self._cmds}')
        # svc.log.dbg(f'args    : {self._args}')

        if show_err_msg:
            self.report_err_msg()
        else:
            # at this point: the cmds to run are set
            # add any prereqs based on the current chosen commands
            self._add_prereqs()

    # -------------------
    ## check if the CLI value is a known argument.
    # @param arg          the full argument name from the CLI e.g. "--some-arg"
    # @param curr_cmd     flag indicating there is a current cmd (True) or not (False)
    # @param curr_arg     flag indicating there is a current argument in use (True) or not (False)
    # @param args_so_far  list of arguments from the CLI; used to find duplicates
    # @return None
    def _is_an_arg(self, arg, curr_cmd, curr_arg, args_so_far):
        if arg not in self._args_info:
            svc.log.err(f'arg "{arg}" is not found in args_info: "{arg}", missing "--"?')
            # not a recognized argument
            return False, arg

        arg_name = arg.lstrip('-').replace('-', '_')
        if not hasattr(self._args, arg_name):
            # not a recognized argument
            return False, curr_arg

        if curr_cmd not in self._args_info[arg]['cmds']:
            # the current recognized argument is applicable to the last cmd entered or no cmd was specified so far
            svc.log.err(f'arg "{arg}" is not valid for cmd: "{curr_cmd}"')
            return False, curr_arg

        # svc.log.dbg(f'check1 arg:{arg_name} type:{self._args_info[arg]["type"]}')
        # this is a recognized argument, set it to the default based on the type
        default = self._args_info[arg]['default']
        if self._args_info[arg]['type'] == 'bool':
            # bools are set to True if they appear in the CLI
            default = True
            curr_arg = None
            setattr(self._args, arg_name, default)
        elif self._args_info[arg]['type'] in ('int', 'float', 'str'):
            setattr(self._args, arg_name, default)
            curr_arg = arg
        else:  # pragma: no cover  it's a bug, does not occur in UTs
            svc.abort(f'unknown cli type: {self._args_info[arg]["type"]}')

        # check if the current argument is already in use
        if curr_arg is None:
            pass
        elif curr_arg in args_so_far:
            # it's already in use, warn the caller
            svc.log.err(f'args cannot be used more than once: "{curr_arg}"')
        else:
            # not in use, so save it
            args_so_far.append(curr_arg)

        return True, curr_arg

    # -------------------
    ## check if this arg is second value .e.g. the value 22 in "--some-int 22"
    # @param arg          the full argument name from the CLI e.g. "--some-arg"
    # @param curr_arg     flag indicating there is a current argument in use (True) or not (False)
    # @return True if it is a valid 2nd value, False otherwise
    def _is_2nd_value(self, arg, curr_arg):
        if curr_arg is None:
            # there is no current argument, so this is some value; likely an error
            return False

        if arg not in self._args_info:
            svc.log.err(f'arg "{arg}" is not found in args_info: "{arg}", missing "--"?')
            # not a recognized argument
            return False

        arg_name = self._args_info[curr_arg]['arg_name']
        if self._args_info[curr_arg]['type'] == 'int':
            setattr(self._args, arg_name, int(arg))
        elif self._args_info[curr_arg]['type'] == 'float':
            setattr(self._args, arg_name, float(arg))
        elif self._args_info[curr_arg]['type'] == 'str':
            setattr(self._args, arg_name, arg)
        else:  # pragma: no cover  it's a bug, does not occur in UTs
            svc.abort(f'unknown cli type: {self._args_info[arg]["type"]}')

        # svc.log.dbg(f'get_cli_info: _args:{self._args}')
        return True

    # -------------------
    ## callback when an unknown CLI arg is found.
    # Normally this is overridden when using this base class
    #
    # @param _arg  the CLI argument found
    # @return True if no error occurred, False when an error occurred
    def handle_unknown_arg(self, _arg):
        # default, just ignore it
        return True  # pragma: no cover
