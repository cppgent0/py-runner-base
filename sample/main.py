from sample.task1 import Task1
from sample.task2 import Task2
from sample.task3 import Task3
from src.py_runner_base.svc import svc
from src.py_runner_base.toolbox_base import ToolboxBase


# -------------------
class ToolboxApp:
    # -------------------
    def __init__(self):
        svc.init()

        self.base = ToolboxBase()

        # build toolbox from the base and the mixins wanted
        new_bases = (
            Task1,  # _ do Task1
            Task2,  # _ do Task2
            Task3,  # _ do Task3
        )

        for clazz in new_bases:
            clazz().register(self.base)

    # -------------------
    def run(self):
        ok = self.base.curr_cmd.get_cli_info()
        if not ok:
            # svc.log.dbg('get_cli_info returned false')
            svc.rc += 1
            return

        svc.log.dbg(f'cmds: {self.base.curr_cmd.cmds}')
        for cmd in self.base.curr_cmd.cmds:
            # svc.log.dbg(f'curr_cmd: {cmd}')
            self.base.run_cmd(cmd)


# --------------------
## mainline
def main():
    app = ToolboxApp()
    app.run()


# --------------------
if __name__ == '__main__':
    main()
