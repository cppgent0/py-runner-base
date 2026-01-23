# -------------------
from falcon_logger import FalconLogger


# -------------------
class SingletonServices:
    whoami = 'sample'

    ## return code
    rc = 0

    ## holds reference to logger
    log = None

    # -------------------
    def init(self):
        self.log = FalconLogger(mode='immediate')
        self.log.set_format('prefix')


svc = SingletonServices()
