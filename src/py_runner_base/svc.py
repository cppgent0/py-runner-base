# -------------------
## holds various singletons needed for RunnerBase and other classes
class SingletonServices:  # pylint: disable=too-few-public-methods
    ## return code
    rc = 0

    ## holds reference to logger
    log = None

    # -------------------
    ## abort the session
    # @param msg (optional) the message to display
    @staticmethod
    def abort(msg=None):
        svc.rc += 1

        if msg is None:
            line = 'ABRT: session aborted'
        else:
            line = f'ABRT: {msg}'

        # logger may or may not be defined
        import sys

        if svc.log is None:
            print(line, flush=True)
        else:
            svc.log.err(line)
        sys.stdin.flush()
        sys.exit(svc.rc)


svc = SingletonServices()
