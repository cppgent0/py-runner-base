from falcon_logger import FalconLogger


# -------------------
class SingletonServices:
    ## return code
    rc = 0

    ## holds reference to logger
    log = None

    # ## holds the current command being run
    # curr_cmd = None

    # ## holds reference to Cfg
    # cfg = None

    # -------------------
    def init(self):
        self.log = FalconLogger(mode='immediate')
        self.log.set_format('prefix')


svc = SingletonServices()
