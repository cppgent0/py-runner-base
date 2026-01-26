from falcon_logger import FalconLogger

from src.py_runner_base.svc import svc


# --------------------
def helper_init():
    svc.log = FalconLogger(mode='ut')
    svc.log.set_format('none')
    svc.log.ut_clear()
    svc.rc = 0
