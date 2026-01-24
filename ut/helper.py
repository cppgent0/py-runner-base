from falcon_logger import FalconLogger

from src.py_runner_base.svc import svc



# --------------------
def helper_init():
    svc.log = FalconLogger(mode='ut')
    svc.log.set_format('none')
    svc.log.ut_clear()

# class Task1:
#     def run(self):
#         svc.log.line('task1: running')
#
#
# class Task2:
#     def run(self):
#         svc.log.line('task2: running')
#
