import sys
import unittest
from unittest.mock import patch

import pytest
from helper import helper_init, svc

from src.py_runner_base.runner_base import RunnerBase
from src.py_runner_base.svc import svc as mut_svc


# -------------------
## UT for running misc functions
class TestTp018RunnerMisc(unittest.TestCase):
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
    class BadTask1:
        # missing register()

        def fn_bad(self):
            svc.log.line('fn_bad: running')
            return 0

    # -------------------
    class BadTask2:
        # has register but it is not a function
        register = 1

        def fn_bad(self):
            svc.log.line('fn_bad: running')
            return 0

    # -------------------
    class BadTask3:  # pylint: disable=too-few-public-methods
        # has mandatory arg1
        def __init__(self, arg1):
            self.arg1 = arg1

    # -------------------
    def test_tp018_runner_rc(self):
        svc.log.ut_clear()
        mut_svc.rc = 0
        self.assertEqual(0, self.mut.rc)

        mut_svc.rc = 1
        self.assertEqual(1, self.mut.rc)

        self.mut.run_all()
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('py-runner-base: rc=1, cannot run', svc.log.ut_lines[0])

    # -------------------
    class TaskPass:
        def register(self, runner):
            runner.add_cmd('taskpass', self.fn, 'taskpass')

        def fn(self):
            svc.log.line('TaskPass.fn: running')
            return 0

    # -------------------
    class TaskFail:
        def register(self, runner):
            runner.add_cmd('taskfail', self.fn, 'taskfail')

        def fn(self):
            svc.log.line('TaskFail.fn: running')
            return 1

    # -------------------
    def test_tp018_runner_run_cmd(self):
        svc.log.ut_clear()
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        mut_svc.rc = 0
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskPass)
        self.mut.register(self.TaskFail)
        self.assertFalse(self.mut.dry_run)

        mut_svc.rc = 0
        svc.log.ut_clear()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))
        rc = self.mut.run_cmd('taskfail')
        self.assertEqual(1, rc)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('TaskFail.fn: running', svc.log.ut_lines[0])

        mut_svc.rc = 0
        svc.log.ut_clear()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))
        rc = self.mut.run_cmd('taskpass')
        self.assertEqual(0, rc)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('TaskPass.fn: running', svc.log.ut_lines[0])

        mut_svc.rc = 0
        svc.log.ut_clear()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))
        rc = self.mut.run_cmd('badcmd')
        self.assertEqual(1, rc)
        self.assertEqual(3, len(svc.log.ut_lines))
        self.assertEqual('ut: unknown command: badcmd', svc.log.ut_lines[0])
        self.assertEqual('   taskpass            : taskpass', svc.log.ut_lines[1])
        self.assertEqual('   taskfail            : taskfail', svc.log.ut_lines[2])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', '-n', 'taskfail'])
    def test_tp011_runner_run_dry_run(self):
        svc.log.ut_clear()
        mut_svc.rc = 0
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskFail)
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.get_cli_info()
        self.mut.run_all()
        self.assertEqual(0, mut_svc.rc)
        self.assertTrue(self.mut.dry_run)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('dry_run cmd: taskfail', svc.log.ut_lines[0])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', '-n', 'taskpass', 'taskfail'])
    def test_tp011_runner_run_del_cmd(self):
        svc.log.ut_clear()
        mut_svc.rc = 0
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskPass)
        self.mut.register(self.TaskFail)
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.get_cli_info()
        self.assertEqual(['taskpass', 'taskfail'], self.mut.cmds)
        self.mut.delete_cmd('taskfail')
        self.assertEqual(['taskpass'], self.mut.cmds)
        self.mut.run_all()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('dry_run cmd: taskpass', svc.log.ut_lines[0])

    # -------------------
    def test_tp011_runner_run_abort(self):
        svc.log.ut_clear()

        mut_svc.rc = 0
        with pytest.raises(SystemExit) as excp:
            mut_svc.abort('test')
        self.assertEqual(mut_svc.rc, 1)
        self.assertEqual(str(excp.value), '1')
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual(svc.log.ut_lines[0], 'ABRT: test')
