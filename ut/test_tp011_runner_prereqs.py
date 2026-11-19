import sys
import unittest
from unittest.mock import patch

import pytest
from helper import helper_init, svc

from src.py_runner_base.runner_base import RunnerBase
from src.py_runner_base.svc import svc as mut_svc


# -------------------
## UT for runner with Prereqs defined
class TestTp011RunnerPrereqs(unittest.TestCase):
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
            runner.add_cmd('taska', self.fn, 'taska', prereqs=['taskd'], sort_idx=3)

        def fn(self):
            svc.log.line('TaskA.fn: running')
            return 0

    # -------------------
    class TaskB:
        def register(self, runner):
            runner.add_cmd('taskb', self.fn, 'taskb', sort_idx=2)

        def fn(self):
            svc.log.line('TaskB.fn: running')
            return 1

    # -------------------
    class TaskC:
        def register(self, runner):
            runner.add_cmd('taskc', self.fn, 'taskc', sort_idx=0)

        def fn(self):
            svc.log.line('TaskC.fn: running')
            return 0

    # -------------------
    class TaskD:
        def register(self, runner):
            runner.add_cmd('taskd', self.fn, 'taskd', sort_idx=1)

        def fn(self):
            svc.log.line('TaskD.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taska'])
    def test_tp011_runner_run_prereqs(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        mut_svc.rc = 0
        self.mut.sort_order = 'entered'
        self.mut.register([self.TaskA])  # list
        self.mut.register((self.TaskC, self.TaskB))  # tuple
        self.mut.register(self.TaskD)
        self.assertEqual(0, len(svc.log.ut_lines))

        # get CLI info
        self.assertTrue(self.mut.nothing_chosen())
        self.assertEqual([], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty
        self.mut.get_cli_info()
        self.assertFalse(self.mut.nothing_chosen())
        # check prereqs automatically added
        self.assertEqual(['taskd', 'taska'], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty

        self.mut.run_all()
        self.assertEqual(2, len(svc.log.ut_lines))
        self.assertEqual('TaskD.fn: running', svc.log.ut_lines[0])
        self.assertEqual('TaskA.fn: running', svc.log.ut_lines[1])

    # -------------------
    class TaskE:
        def register(self, runner):
            runner.add_cmd('taske', self.fn, 'taske', prereqs='taskf')

        def fn(self):
            svc.log.line('TaskE.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taske'])
    def test_tp011_runner_run_unknown_prereq(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        mut_svc.rc = 0
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskE)
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))

        with pytest.raises(ValueError) as excp:
            self.mut.get_cli_info()
        self.assertEqual('missing prereq(s). Add those commands', str(excp.value))
        self.assertEqual(1, mut_svc.rc)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('prereq is not registered: taskf', svc.log.ut_lines[0])

    # -------------------
    class TaskF:
        def register(self, runner):
            # taskd is defined above
            runner.add_cmd('taskf', self.fn, 'taskf', prereqs='taskd')

        def fn(self):
            svc.log.line('TaskF.fn: running')
            return 0

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taskd', 'taskf'])
    def test_tp011_runner_run_prereq_already_exists1(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        mut_svc.rc = 0
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskD)
        self.mut.register(self.TaskF)
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.get_cli_info()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))
        # check that the prereqs are installed the correct order
        self.assertEqual(['taskd', 'taskf'], self.mut.cmds)

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taskf', 'taskd'])  # reverse order
    def test_tp011_runner_run_prereq_already_exists2(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        mut_svc.rc = 0
        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskD)
        self.mut.register(self.TaskF)
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.get_cli_info()
        self.assertEqual(0, mut_svc.rc)
        self.assertEqual(0, len(svc.log.ut_lines))
        # check that the prereqs are installed the correct order
        self.assertEqual(['taskd', 'taskf'], self.mut.cmds)
