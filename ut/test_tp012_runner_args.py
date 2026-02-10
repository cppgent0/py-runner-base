import sys
import unittest
from unittest.mock import patch

from helper import helper_init, svc

from src.py_runner_base.runner_base import RunnerBase
from src.py_runner_base.svc import svc as mut_svc


# -------------------
## UT for runner with Prereqs defined
class TestTp012RunnerPrereqs(unittest.TestCase):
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
    class TaskA:
        def register(self, runner):
            runner.add_cmd('taska', self.fn, 'taska')

        def fn(self):
            svc.log.line('TaskA.fn: running')
            return 0

    # -------------------
    class UtRunner(RunnerBase):
        # -------------------
        def __init__(self):
            super().__init__()
            self.init_runner_base(logger=svc.log, prefix='ut')

        # -------------------
        def handle_unknown_arg(self, arg):
            self._args.append(arg)
            svc.log.line(f'UtRunner.handle_unknown_arg: "{arg}"')
            return bool(arg == 'arg-ok')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', 'arg-ok'])
    def test_tp012_runner_run_args_ok(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        self.assertEqual(['taska'], runner.cmds)
        self.assertEqual(['arg-ok'], runner.args)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('UtRunner.handle_unknown_arg: "arg-ok"', svc.log.ut_lines[0])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska', 'arg-ok', 'arg-bad'])
    def test_tp012_runner_run_args_fail(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        self.assertEqual(['taska'], runner.cmds)
        self.assertEqual(['arg-ok', 'arg-bad'], runner.args)
        self.assertEqual(5, len(svc.log.ut_lines))
        self.assertEqual('UtRunner.handle_unknown_arg: "arg-ok"', svc.log.ut_lines[0])
        self.assertEqual('UtRunner.handle_unknown_arg: "arg-bad"', svc.log.ut_lines[1])
        self.assertRegex(svc.log.ut_lines[2], r'ut:\sv')
        self.assertEqual('Choose one of these:', svc.log.ut_lines[3])
        self.assertEqual('        taska               : taska', svc.log.ut_lines[4])
