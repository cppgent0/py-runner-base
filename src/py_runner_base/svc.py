# -------------------
class SingletonServices:
    whoami = 'runner_base'

    ## return code
    rc = 0

    ## holds reference to logger
    log = None


svc = SingletonServices()
