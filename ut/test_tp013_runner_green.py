import sys
import unittest
from unittest.mock import patch

from helper import helper_init, svc

from src.py_runner_base.runner_base import RunnerBase
from src.py_runner_base.svc import svc as mut_svc


# -------------------
## UT for runner with Prereqs defined
class TestTp012RunnerGreen(unittest.TestCase):
    mut = None

    # --------------------
    ## done once at start of the unit test suite
    @classmethod
    def setUpClass(cls):
        pass

    # -------------------
    ## done once at start of each unit test in the suite
    def setUp(self):
        print('')
        helper_init()
        self.mut = RunnerBase()

    # -------------------
    ## done once at end of each unit test in the suite
    def tearDown(self):
        self.mut = None

    # --------------------
    ## done once at end of the unit test suite
    @classmethod
    def tearDownClass(cls):
        pass

    # -------------------
    class UtRunner(RunnerBase):
        # -------------------
        def __init__(self):
            super().__init__()
            self.init_runner_base(logger=svc.log, prefix='ut')

        # -------------------
        def handle_unknown_arg(self, arg):
            svc.log.line(f'UtRunner.handle_unknown_arg: "{arg}"')
            return False

    # -------------------
    class TaskA:
        def __init__(self):
            self._runner = None

        def register(self, runner):
            self._runner = runner
            runner.add_cmd('taska', self.fn, 'taska desc')
            runner.add_bool_arg('taska', '--bool')
            runner.add_int_arg('taska', '--int', default=42)
            runner.add_str_arg('taska', '--str', default='default')
            runner.add_float_arg('taska', '--float', default='3.14')
            runner.add_int_arg('taska', '--rc', default=0)

        def fn(self):
            svc.log.line('TaskA.fn: running')
            svc.log.line(f'TaskA.fn: bool : {self._runner.args.bool}')
            svc.log.line(f'TaskA.fn: int  : {self._runner.args.int}')
            svc.log.line(f'TaskA.fn: str  : {self._runner.args.str}')
            svc.log.line(f'TaskA.fn: float: {self._runner.args.float}')
            svc.log.line(f'TaskA.fn: rc   : {self._runner.args.rc}')
            return self._runner.args.rc

    # -------------------
    class TaskB:
        def __init__(self):
            self._runner = None

        def register(self, runner):
            self._runner = runner
            runner.add_cmd('taskb', self.fn, 'taskb desc')

        def fn(self):
            svc.log.line('TaskB.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0'])
    def test_tp012_runner_run_green01(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : False')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '99'])
    def test_tp012_runner_run_green02(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 99)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : False')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 99')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool'])
    def test_tp012_runner_run_green03(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int'])
    def test_tp012_runner_run_green04(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22'])
    def test_tp012_runner_run_green05(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22', '--str'])
    def test_tp012_runner_run_green06(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22', '--str', 'my-val'])
    def test_tp012_runner_run_green07(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22', '--str', 'my-val', '--float'])
    def test_tp012_runner_run_green08(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22', '--str', 'my-val', '--float', '2.71'])
    def test_tp012_runner_run_green09(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--int', '22', '--str', 'my-val', '--float', '2.71', 'taskb'])
    def test_tp012_runner_run_green10(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)
        runner.register(self.TaskB)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(7, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')
        self.assertEqual(svc.log.ut_lines[6], 'TaskB.fn: running')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--int', '22', '--str', 'my-val', '--float', '2.71'])
    def test_tp012_runner_run_green11(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : False')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 22')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--int', '--str', 'my-val', '--float', '2.71'])
    def test_tp012_runner_run_green12(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : False')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--str', 'my-val', '--float', '2.71'])
    def test_tp012_runner_run_green13(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : my-val')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--str', '--float', '2.71'])
    def test_tp012_runner_run_green14(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 2.71')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--str', '--float'])
    def test_tp012_runner_run_green15(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--bool', '--float'])
    def test_tp012_runner_run_green16(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', '--rc', '0', '--float', '--bool'])
    def test_tp012_runner_run_green17(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        rc = runner.run_all()
        self.assertEqual(rc, 0)

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + svc.log.ut_lines[idx], flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'TaskA.fn: running')
        self.assertEqual(svc.log.ut_lines[1], 'TaskA.fn: bool : True')
        self.assertEqual(svc.log.ut_lines[2], 'TaskA.fn: int  : 42')
        self.assertEqual(svc.log.ut_lines[3], 'TaskA.fn: str  : default')
        self.assertEqual(svc.log.ut_lines[4], 'TaskA.fn: float: 3.14')
        self.assertEqual(svc.log.ut_lines[5], 'TaskA.fn: rc   : 0')
