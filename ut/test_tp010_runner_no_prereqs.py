import sys
import unittest
from unittest.mock import patch

from helper import helper_init, svc

from src.py_runner_base.runner_base import RunnerBase


# -------------------
## UT for Runner with no Prereqs defined
class TestTp010RunnerNoPrereqs(unittest.TestCase):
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
            runner.add_cmd('taska', self.fn, 'taska', sort_idx=3)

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
    @patch.object(sys, 'argv', ['prog_name', 'taska', 'taskb', 'taskc', 'taskd'])
    def test_tp010_runner_run_no_prereqs_created(self):
        # default sort order is "created"
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        self.mut.register(self.TaskC)
        self.mut.register([self.TaskA])  # list
        self.mut.register((self.TaskD, self.TaskB))  # tuple
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.report_err_msg()
        # check help order is the sort order:
        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertRegex(
            svc.log.ut_lines[0],
            r'ut:\s+v',
        )
        self.assertEqual('Choose one of these:', svc.log.ut_lines[1])
        self.assertEqual('        taskc               : taskc', svc.log.ut_lines[2])
        self.assertEqual('        taska               : taska', svc.log.ut_lines[3])
        self.assertEqual('        taskd               : taskd', svc.log.ut_lines[4])
        self.assertEqual('        taskb               : taskb', svc.log.ut_lines[5])

        svc.log.ut_clear()
        self.mut.run_all()
        # nothing run
        self.assertEqual(0, len(svc.log.ut_lines))

        # get CLI info
        self.assertTrue(self.mut.nothing_chosen())
        self.assertEqual([], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty
        self.mut.get_cli_info()
        self.assertFalse(self.mut.nothing_chosen())
        self.assertEqual(['taska', 'taskb', 'taskc', 'taskd'], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty

        # sort order is: created
        # check run order is the sort order:
        self.assertEqual('created', self.mut.sort_order)
        self.mut.run_all()
        self.assertEqual(4, len(svc.log.ut_lines))
        self.assertEqual('TaskC.fn: running', svc.log.ut_lines[0])
        self.assertEqual('TaskA.fn: running', svc.log.ut_lines[1])
        self.assertEqual('TaskD.fn: running', svc.log.ut_lines[2])
        self.assertEqual('TaskB.fn: running', svc.log.ut_lines[3])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taskd', 'taskb', 'taska', 'taskc'])
    def test_tp010_runner_run_no_prereqs_entered(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')

        self.mut.sort_order = 'entered'
        self.mut.register(self.TaskC)
        self.mut.register([self.TaskA])  # list
        self.mut.register((self.TaskD, self.TaskB))  # tuple
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.report_err_msg()
        # check help order is the created order
        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertRegex(
            svc.log.ut_lines[0],
            r'ut:\s+v',
        )
        self.assertEqual('Choose one of these:', svc.log.ut_lines[1])
        self.assertEqual('        taskc               : taskc', svc.log.ut_lines[2])
        self.assertEqual('        taska               : taska', svc.log.ut_lines[3])
        self.assertEqual('        taskd               : taskd', svc.log.ut_lines[4])
        self.assertEqual('        taskb               : taskb', svc.log.ut_lines[5])

        svc.log.ut_clear()
        self.mut.run_all()
        # nothing run
        self.assertEqual(0, len(svc.log.ut_lines))

        # get CLI info
        self.assertTrue(self.mut.nothing_chosen())
        self.assertEqual([], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty
        self.mut.get_cli_info()
        self.assertFalse(self.mut.nothing_chosen())
        self.assertEqual(['taskd', 'taskb', 'taska', 'taskc'], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty

        # sort order is: entered
        # check run order is the sort order:
        self.assertEqual('entered', self.mut.sort_order)
        self.mut.run_all()
        self.assertEqual(4, len(svc.log.ut_lines))
        self.assertEqual('TaskD.fn: running', svc.log.ut_lines[0])
        self.assertEqual('TaskB.fn: running', svc.log.ut_lines[1])
        self.assertEqual('TaskA.fn: running', svc.log.ut_lines[2])
        self.assertEqual('TaskC.fn: running', svc.log.ut_lines[3])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taskd', 'taskb', 'taska', 'taskc'])
    def test_tp010_runner_run_no_prereqs_alpha(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')

        self.mut.sort_order = 'alpha'
        self.mut.register(self.TaskC)
        self.mut.register([self.TaskA])  # list
        self.mut.register((self.TaskD, self.TaskB))  # tuple
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.report_err_msg()
        # check help order is the sort order:
        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertRegex(
            svc.log.ut_lines[0],
            r'ut:\s+v',
        )
        self.assertEqual('Choose one of these:', svc.log.ut_lines[1])
        self.assertEqual('        taska               : taska', svc.log.ut_lines[2])
        self.assertEqual('        taskb               : taskb', svc.log.ut_lines[3])
        self.assertEqual('        taskc               : taskc', svc.log.ut_lines[4])
        self.assertEqual('        taskd               : taskd', svc.log.ut_lines[5])

        svc.log.ut_clear()
        self.mut.run_all()
        # nothing run
        self.assertEqual(0, len(svc.log.ut_lines))

        # get CLI info
        self.assertTrue(self.mut.nothing_chosen())
        self.assertEqual([], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty
        self.mut.get_cli_info()
        self.assertFalse(self.mut.nothing_chosen())
        self.assertEqual(['taskd', 'taskb', 'taska', 'taskc'], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty

        # sort order is: alphabetic
        # check run order is the sort order:
        self.assertEqual('alpha', self.mut.sort_order)
        self.mut.run_all()
        self.assertEqual(4, len(svc.log.ut_lines))
        self.assertEqual('TaskA.fn: running', svc.log.ut_lines[0])
        self.assertEqual('TaskB.fn: running', svc.log.ut_lines[1])
        self.assertEqual('TaskC.fn: running', svc.log.ut_lines[2])
        self.assertEqual('TaskD.fn: running', svc.log.ut_lines[3])

    # -------------------
    @patch.object(sys, 'argv', ['prog_name', 'taskd', 'taskb', 'taska', 'taskc'])
    def test_tp010_runner_run_no_prereqs_index(self):
        self.mut.init_runner_base(logger=svc.log, prefix='ut')

        self.mut.sort_order = 'index'
        self.mut.register(self.TaskC)
        self.mut.register([self.TaskA])  # list
        self.mut.register((self.TaskD, self.TaskB))  # tuple
        self.assertEqual(0, len(svc.log.ut_lines))

        self.mut.report_err_msg()
        # check help order is the sort order:
        self.assertEqual(6, len(svc.log.ut_lines))
        self.assertRegex(
            svc.log.ut_lines[0],
            r'ut:\s+v',
        )
        self.assertEqual('Choose one of these:', svc.log.ut_lines[1])
        self.assertEqual('        taskc               : taskc', svc.log.ut_lines[2])
        self.assertEqual('        taskd               : taskd', svc.log.ut_lines[3])
        self.assertEqual('        taskb               : taskb', svc.log.ut_lines[4])
        self.assertEqual('        taska               : taska', svc.log.ut_lines[5])

        svc.log.ut_clear()
        self.mut.run_all()
        # nothing run
        self.assertEqual(0, len(svc.log.ut_lines))

        # get CLI info
        self.assertTrue(self.mut.nothing_chosen())
        self.assertEqual([], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty
        self.mut.get_cli_info()
        self.assertFalse(self.mut.nothing_chosen())
        self.assertEqual(['taskd', 'taskb', 'taska', 'taskc'], self.mut.cmds)
        self.assertFalse(vars(self.mut.args))  # is empty

        # sort order is: sorting index
        self.assertEqual('index', self.mut.sort_order)
        self.mut.run_all()
        # check run order is the sort order:
        self.assertEqual(4, len(svc.log.ut_lines))
        self.assertEqual('TaskC.fn: running', svc.log.ut_lines[0])
        self.assertEqual('TaskD.fn: running', svc.log.ut_lines[1])
        self.assertEqual('TaskB.fn: running', svc.log.ut_lines[2])
        self.assertEqual('TaskA.fn: running', svc.log.ut_lines[3])
