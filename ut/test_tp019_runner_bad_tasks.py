import unittest

import pytest

from helper import helper_init, svc
from src.py_runner_base.runner_base import RunnerBase
from src.py_runner_base.svc import svc as mut_svc


# -------------------
## UT for running bad tasks
class TestTp019RunnerBadTasks(unittest.TestCase):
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
    def test_tp019_runner_bad_tasks(self):
        mut_svc.rc = 0
        self.mut.init_runner_base(logger=svc.log, prefix='ut')
        self.mut.register(self.BadTask1)  # tuple
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('task class is missing function register(): BadTask1', svc.log.ut_lines[0])
        self.assertEqual(1, mut_svc.rc)

        mut_svc.rc = 0
        with pytest.raises(TypeError) as excp:
            self.mut.register('bad_class')
        self.assertEqual('register expects a tuple or list or a single class, actual: <class \'str\'>',
                         str(excp.value))
        self.assertEqual(1, mut_svc.rc)

        # bad class: register is not a function
        svc.log.ut_clear()
        mut_svc.rc = 0
        self.mut.register(self.BadTask2)
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('task class register() is not callable: BadTask2', svc.log.ut_lines[0])
        self.assertEqual(1, mut_svc.rc)

        # bad class: register is not a function
        svc.log.ut_clear()
        mut_svc.rc = 0
        self.mut.register(self.BadTask3)
        self.assertEqual(2, len(svc.log.ut_lines))
        self.assertEqual('failed to instantiate class: BadTask3', svc.log.ut_lines[0])
        self.assertRegex(svc.log.ut_lines[1], r'missing 1 required positional argument: \'arg1\'')
        self.assertEqual(1, mut_svc.rc)
