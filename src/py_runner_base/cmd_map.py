from src.py_runner_base.svc import svc


# --------------------
class CmdMap:
    # --------------------
    def __init__(self):
        ## list of all commands
        self._cmd_map = {}
        ## help for the commands
        self._help_info = []

    # --------------------
    def add_cmd(self, cmd, cmd_fn, desc):
        if self.is_registered(cmd):
            svc.log.warn(f'command already registered: {cmd}, skipping')
            return

        self._cmd_map[cmd] = cmd_fn
        self._help_info.append(f'{cmd: <20}: {desc}')

    # --------------------
    @property
    def valid_cmds(self):
        return list(self._cmd_map.keys())

    # --------------------
    def is_registered(self, cmd):
        return cmd in self._cmd_map

    # --------------------
    def check_valid_cmd(self, pfx, cmd):
        if self.is_registered(cmd):
            return True

        svc.log.raw(f'{pfx}: unknown command:', cmd)
        self.print_help('   ')
        return False

    # --------------------
    def get_fn(self, cmd):
        if not self.is_registered(cmd):
            svc.log.err(f'unknown command: {cmd}')
            return None

        return self._cmd_map[cmd]

    # --------------------
    def print_help(self, prefix=''):
        for line in self._help_info:
            svc.log.raw(f'{prefix}{line}')
