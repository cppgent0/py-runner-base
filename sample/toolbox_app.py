from .task1 import Task1
from .task2 import Task2
from .task3 import Task3
from .task4 import Task4
from .task_runner import TaskRunner
from .svc import svc

# -------------------
class ToolboxApp:
    # -------------------
    def __init__(self):
        svc.init()

        self._runner = TaskRunner()

        # build toolbox from the base and the mixins wanted
        tasks = (
            Task1,  # _ do Task1
            Task2,  # _ do Task2
        )
        # can be a tuple, a list, or an individual class
        self._runner.register(tasks)
        self._runner.register([Task3])
        self._runner.register(Task4)

    # -------------------
    def run(self):
        ok = self._runner.get_cli_info()
        if not ok:
            # svc.log.dbg('get_cli_info returned false')
            svc.rc += 1
            return

        self._runner.run_all()
