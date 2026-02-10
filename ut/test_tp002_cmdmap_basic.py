import unittest

from helper import helper_init, svc

from src.py_runner_base.cmd_map import CmdMap


# -------------------
## UT for CmdMap basic functions
class TestTp002CmdMapVBasic(unittest.TestCase):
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
        self.mut = CmdMap()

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
    def fn_a(self):
        svc.log.line('fn_a: running')

    # -------------------
    def fn_b(self):
        svc.log.line('fn_b: running')

    # -------------------
    def fn_c(self):
        svc.log.line('fn_c: running')

    # -------------------
    def test_tp002_cmdmap_add_cmd(self):
        fn = self.mut.get_fn('task5')
        prereqs = self.mut.get_prereqs('task5')
        self.assertFalse(self.mut.is_registered('task5'))
        self.assertIsNone(fn)
        self.assertIsNone(prereqs)
        self.assertEqual(2, len(svc.log.ut_lines))
        self.assertEqual('get_fn: unknown command: task5', svc.log.ut_lines[0])
        self.assertEqual('get_prereqs: unknown command: task5', svc.log.ut_lines[1])

        svc.log.ut_clear()
        self.mut.add_cmd('task2', self.fn_a, 'task2 help')
        self.mut.add_cmd('task5', self.fn_a, 'task5 help', prereqs=['task2'])
        self.assertTrue(self.mut.is_registered('task5'))
        fn = self.mut.get_fn('task5')
        prereqs = self.mut.get_prereqs('task5')
        self.assertIsNotNone(fn)
        self.assertIsNotNone(prereqs)
        self.assertEqual(0, len(svc.log.ut_lines))
        self.assertTrue(self.mut.check_valid_cmd('pfx1', 'task5'))

        svc.log.ut_clear()
        self.assertFalse(self.mut.check_valid_cmd('pfx2', 'task3'))
        self.assertEqual(3, len(svc.log.ut_lines))
        self.assertEqual('pfx2: unknown command: task3', svc.log.ut_lines[0])
        self.assertEqual('   task2               : task2 help', svc.log.ut_lines[1])
        self.assertEqual('   task5               : task5 help', svc.log.ut_lines[2])

        svc.log.ut_clear()
        self.mut.add_cmd('task3', self.fn_b, 'task3 help')
        self.assertEqual(0, len(svc.log.ut_lines))
        self.mut.add_cmd('task3', self.fn_c, 'xx')
        self.assertEqual(1, len(svc.log.ut_lines))
        self.assertEqual('command already registered: task3, skipping', svc.log.ut_lines[0])
