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
        print('', flush=True)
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

    # === bool related

    # -------------------
    class TaskA:
        def register(self, runner):
            runner.add_cmd('task-a', self.fn, 'task-a desc')
            runner.add_bool_arg('task-a', '--arg-ok')

        def fn(self):
            svc.log.line('TaskA.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-a', '--arg-ok'])
    def test_tp012_runner_run_args_ok(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        self.assertEqual(['task-a'], runner.cmds)
        self.assertEqual({'arg_ok': True}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-a', '--arg-ok', 'arg-bad'])
    def test_tp012_runner_run_args_fail(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskA)

        runner.get_cli_info()
        self.assertEqual(['task-a'], runner.cmds)
        self.assertEqual({'arg_ok': True}, vars(runner.args))

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        self.assertEqual(4, len(svc.log.ut_lines))
        self.assertEqual('UtRunner.handle_unknown_arg: "arg-bad"', svc.log.ut_lines[0])
        self.assertRegex(svc.log.ut_lines[1], r'ut:\sv')
        self.assertEqual('Choose one of these:', svc.log.ut_lines[2])
        self.assertEqual('        task-a              : task-a desc', svc.log.ut_lines[3])

    # === int related

    # -------------------
    class TaskB:
        def register(self, runner):
            runner.add_cmd('task-b', self.fn, 'task-b desc')
            runner.add_int_arg('task-b', '--int')

        def fn(self):
            svc.log.line('TaskB.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-b', '--int'])
    def test_tp012_runner_run_args_int1(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskB)

        runner.get_cli_info()
        self.assertEqual(['task-b'], runner.cmds)
        self.assertEqual({'int': 0}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual(0, runner.args.int)

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-b', '--int', '22'])
    def test_tp012_runner_run_args_int2(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskB)

        runner.get_cli_info()
        self.assertEqual(['task-b'], runner.cmds)
        self.assertEqual({'int': 22}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual(22, runner.args.int)

    # === float related

    # -------------------
    class TaskC:
        def register(self, runner):
            runner.add_cmd('task-c', self.fn, 'task-c desc')
            runner.add_float_arg('task-c', '--float')

        def fn(self):
            svc.log.line('TaskC.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-c', '--float'])
    def test_tp012_runner_run_args_float1(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskC)

        runner.get_cli_info()
        self.assertEqual(['task-c'], runner.cmds)
        self.assertEqual({'float': 0.0}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual(0, runner.args.float)

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-c', '--float', '3.14'])
    def test_tp012_runner_run_args_float2(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskC)

        runner.get_cli_info()
        self.assertEqual(['task-c'], runner.cmds)
        self.assertEqual({'float': 3.14}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual(3.14, runner.args.float)

    # === str related

    # -------------------
    class TaskD:
        def register(self, runner):
            runner.add_cmd('task-d', self.fn, 'task-d desc')
            runner.add_str_arg('task-d', '--str', default='default')

        def fn(self):
            svc.log.line('TaskD.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-d', '--str'])
    def test_tp012_runner_run_args_str1(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskD)

        runner.get_cli_info()
        self.assertEqual(['task-d'], runner.cmds)
        self.assertEqual({'str': 'default'}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual('default', runner.args.str)

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-d', '--str', 'my-val'])
    def test_tp012_runner_run_args_str2(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskD)

        runner.get_cli_info()
        self.assertEqual(['task-d'], runner.cmds)
        self.assertEqual({'str': 'my-val'}, vars(runner.args))
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertEqual('my-val', runner.args.str)

    # === errors related

    # -------------------
    class TaskE:
        def register(self, runner):
            runner.add_cmd('task-e', self.fn, 'task-e desc')
            runner.add_str_arg('task-e', '--good')

        def fn(self):
            svc.log.line('TaskE.fn: running')
            return 0

    # -------------------
    class TaskF:
        def register(self, runner):
            runner.add_cmd('task-f', self.fn, 'task-f desc')
            # runner.add_str_arg('task-f', '--good')

        def fn(self):
            svc.log.line('TaskF.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-e', 'task-f', '--good'])
    def test_tp012_runner_run_args_wrong_cmd(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskE)
        runner.register(self.TaskF)

        runner.get_cli_info()
        self.assertEqual(['task-e', 'task-f'], runner.cmds)
        self.assertEqual({'good': ''}, vars(runner.args))

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'arg "--good" is not valid for cmd: "task-f"')

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-e', '--good', '--int', '--good'])
    def test_tp012_runner_run_args_double(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskE)
        runner.register(self.TaskF)

        runner.get_cli_info()
        self.assertEqual(['task-e'], runner.cmds)
        self.assertEqual({'good': ''}, vars(runner.args))

        # uncomment to debug
        for idx, line in enumerate(svc.log.ut_lines):
            print(f'{idx}] ' + line, flush=True)

        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'args cannot be used more than once: "--good"')

    # -------------------
    class TaskG:
        def register(self, runner):
            runner.add_cmd('task-g', self.fn, 'task-g desc')
            runner.add_str_arg('task-g', '--good')

        def fn(self):
            svc.log.line('TaskG.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-e', 'task-g', '--good'])
    def test_tp012_runner_run_args_two_tasks_same(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskE)
        runner.register(self.TaskG)

        runner.get_cli_info()
        self.assertEqual(['task-e', 'task-g'], runner.cmds)
        self.assertEqual({'good': ''}, vars(runner.args))

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        # two tasks reuse the same switch, no errors
        self.assertEqual(0, len(svc.log.ut_lines))

    # -------------------
    class TaskH:
        def register(self, runner):
            runner.add_cmd('task-h', self.fn, 'task-h desc')
            runner.add_str_arg('task-h', '--arg1', default='given')
            runner.add_str_arg('task-h', '--arg2', default='not given')

        def fn(self):
            svc.log.line('TaskH.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'task-h', '--arg1'])
    def test_tp012_runner_run_args_is_arg(self):
        svc.log.ut_clear()
        runner = self.UtRunner()
        mut_svc.rc = 0
        runner.sort_order = 'entered'
        runner.register(self.TaskH)

        runner.get_cli_info()
        self.assertEqual(['task-h'], runner.cmds)
        # both are defined
        self.assertEqual({'arg1': 'given', 'arg2': 'not given'}, vars(runner.args))

        self.assertTrue(runner.is_given('--arg1'))
        self.assertFalse(runner.is_given('--arg2'))

        # uncomment to debug
        # for idx, line in enumerate(svc.log.ut_lines):
        #     print(f'{idx}] ' + line, flush=True)

        self.assertEqual(0, len(svc.log.ut_lines))
