import unittest

import pytest

from helper import *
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

    # # -------------------
    # def test_tp002_cmdmap_sort_alpha(self):
    #     self.mut.sort_order = 'alpha'
    # 
    #     self.mut.add_cmd('task3', self.fn_b, 'task3 help')
    #     self.mut.add_cmd('task1', self.fn_c, 'task1 help')
    #     self.mut.add_cmd('task5', self.fn_a, 'task5 help')
    # 
    #     cmds = self.mut.sorted_cmds()
    #     self.assertEqual(3, len(cmds))
    #     self.assertEqual('task1', cmds[0])
    #     self.assertEqual('task3', cmds[1])
    #     self.assertEqual('task5', cmds[2])
    # 
    #     # check help
    #     svc.log.ut_clear()
    #     self.mut.print_help('y ')
    #     self.assertEqual(3, len(svc.log.ut_lines))
    #     self.assertEqual('y task1               : task1 help', svc.log.ut_lines[0])
    #     self.assertEqual('y task3               : task3 help', svc.log.ut_lines[1])
    #     self.assertEqual('y task5               : task5 help', svc.log.ut_lines[2])
    # 
    # # -------------------
    # def test_tp002_cmdmap_sort_index(self):
    #     self.mut.sort_order = 'index'
    # 
    #     self.mut.add_cmd('task2', self.fn_c, 'task2 help', sort_idx=0)
    #     self.mut.add_cmd('task3', self.fn_b, 'task3 help', sort_idx=2)
    #     self.mut.add_cmd('task4', self.fn_a, 'task4 help', sort_idx=1)
    # 
    #     cmds = self.mut.sorted_cmds()
    #     self.assertEqual(3, len(cmds))
    #     self.assertEqual('task2', cmds[0])
    #     self.assertEqual('task4', cmds[1])
    #     self.assertEqual('task3', cmds[2])
    # 
    #     # check help
    #     svc.log.ut_clear()
    #     self.mut.print_help('z ')
    #     self.assertEqual(3, len(svc.log.ut_lines))
    #     self.assertEqual('z task2               : task2 help', svc.log.ut_lines[0])
    #     self.assertEqual('z task4               : task4 help', svc.log.ut_lines[1])
    #     self.assertEqual('z task3               : task3 help', svc.log.ut_lines[2])
    # 
    # # -------------------
    # def test_tp002_cmdmap_sort_entered(self):
    #     self.mut.sort_order = 'entered'
    # 
    #     self.mut.add_cmd('task2', self.fn_c, 'task2 help', sort_idx=0)
    #     self.mut.add_cmd('task3', self.fn_b, 'task3 help', sort_idx=2)
    #     self.mut.add_cmd('task4', self.fn_a, 'task4 help', sort_idx=1)
    # 
    #     self.mut.sort_order = 'created'
    #     entered_cmds = ['task4', 'task2']
    #     cmds = self.mut.sorted_cmds(entered_cmds)
    #     self.assertEqual('task2', cmds[0])
    #     self.assertEqual('task4', cmds[1])
    # 
    #     self.mut.sort_order = 'alpha'
    #     entered_cmds = ['task4', 'task2', 'task3']
    #     cmds = self.mut.sorted_cmds(entered_cmds)
    #     self.assertEqual('task2', cmds[0])
    #     self.assertEqual('task3', cmds[1])
    #     self.assertEqual('task4', cmds[2])
    # 
    #     self.mut.sort_order = 'index'
    #     entered_cmds = ['task4', 'task2', 'task3']
    #     cmds = self.mut.sorted_cmds(entered_cmds)
    #     self.assertEqual('task2', cmds[0])
    #     self.assertEqual('task4', cmds[1])
    #     self.assertEqual('task3', cmds[2])
    # 
    #     entered_cmds = ['task4', 'task2', 'task3']
    #     self.mut.sort_order = 'entered'
    #     cmds = self.mut.sorted_cmds(entered_cmds)
    #     self.assertEqual('task4', cmds[0])
    #     self.assertEqual('task2', cmds[1])
    #     self.assertEqual('task3', cmds[2])
    # 
    #     # check help
    #     svc.log.ut_clear()
    #     self.mut.print_help('w ')
    #     self.assertEqual(3, len(svc.log.ut_lines))
    #     self.assertEqual('w task2               : task2 help', svc.log.ut_lines[0])
    #     self.assertEqual('w task3               : task3 help', svc.log.ut_lines[1])
    #     self.assertEqual('w task4               : task4 help', svc.log.ut_lines[2])
    # 
    # # -------------------
    # def test_tp002_cmdmap_sort_invalid(self):
    #     with pytest.raises(ValueError) as excp:
    #         self.mut.sort_order = 'bad1'
    #     self.assertEqual("invalid choice: bad1, must be one of: ['created', 'entered', 'alpha', 'index']",
    #                      str(excp.value))
    # 
    #     with pytest.raises(RuntimeError) as excp:
    #         self.mut._sort_order = 'bad2'
    #         self.mut.sorted_cmds(['task4', 'task2', 'task3'])
    #     self.assertEqual("invalid sort order: bad2", str(excp.value))
