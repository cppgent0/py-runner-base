from src.py_runner_base.cmd_map import CmdMap
from src.py_runner_base.toolbox_curcmd import ToolboxCurrentCmd


# -------------------
## parent class for toolbox, holds all commands and common data
class ToolboxBase(CmdMap):
    # -------------------
    def __init__(self):
        super().__init__()
        self._curr_cmd = ToolboxCurrentCmd(self)

    # -------------------
    @property
    def curr_cmd(self):
        return self._curr_cmd

    # -------------------
    ## run the given command
    #
    # @param name   the cmd name
    # @return errs
    def run_cmd(self, name):
        errs = 0
        if not self.check_valid_cmd('toolbox', name):
            errs += 1
            return errs
        fn = self.get_fn(name)

        errs += fn()
        return errs
