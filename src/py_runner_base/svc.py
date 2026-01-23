# -------------------
class SingletonServices:  # pylint: disable=too-few-public-methods
    whoami = 'runner_base'

    ## return code
    rc = 0

    ## holds reference to logger
    log = None


svc = SingletonServices()
