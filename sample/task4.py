from .svc import svc


# --------------------
class Task4:
    # --------------------
    def __init__(self):
        self._runner = None

    # --------------------
    def register(self, runner):
        self._runner = runner
        self._runner.add_cmd('task4', self._run, 'run task4')

        # try a bool, int, float and string arg
        self._runner.add_bool_arg('task4', '--bool1')
        self._runner.add_int_arg('task4', '--int1', default=42)
        self._runner.add_str_arg('task4', '--str1', default='default')
        self._runner.add_float_arg('task4', '--float1', default='3.14')

    # --------------------
    def _run(self):
        errs = 0

        # some command lines to try:
        # zpm doit task4
        # zpm doit task4 --bool1
        # zpm doit task4 --bool1 --int1
        # zpm doit task4 --bool1 --int1 22
        # zpm doit task4 --bool1 --int1 22 --str1
        # zpm doit task4 --bool1 --int1 22 --str1 my-val
        # zpm doit task4 --bool1 --int1 22 --str1 my-val --float1
        # zpm doit task4 --bool1 --int1 22 --str1 my-val --float1 2.71
        # zpm doit task4 --bool1 --int1 22 --str1 my-val --float1 2.71 task1
        # zpm doit task4         --int1 22 --str1 my-val
        # zpm doit task4         --int1    --str1 my-val
        # zpm doit task4 --bool1           --str1 my-val
        # zpm doit task4 --bool1           --str1

        done = False
        if self._runner.args.bool1:
            svc.log.line(f'running Task4 bool1 : {str(self._runner.args.bool1): >7}')
            done = True

        svc.log.line(f'running Task4 int1  : {self._runner.args.int1: >7}')
        svc.log.line(f'running Task4 str1  : {self._runner.args.str1: >7}')
        svc.log.line(f'running Task4 float1: {self._runner.args.float1: >7}')

        if not done:
            svc.log.line('running Task4 none')
        return errs
