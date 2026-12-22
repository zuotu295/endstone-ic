"""Offline rule tests. The GenVM boundary is stubbed only for these tests."""
import json
import sys
import unittest
from types import SimpleNamespace as Namespace
from unittest.mock import patch

vm = Namespace(UserError=ValueError)
gl = Namespace(Contract=object, public=Namespace(write=lambda f: f, view=lambda f: f),
               message=Namespace(sender_address="0x01"), vm=vm,
               nondet=Namespace(), eq_principle=Namespace(strict_eq=lambda f: f()))
sdk = Namespace(gl=gl, u256=int, Address=str, TreeMap=dict)
with patch.dict(sys.modules, {"genlayer": sdk}):
    from contracts import main as contract


class Curling(unittest.TestCase):
    def setUp(self):
        gl.message.sender_address = '0x01'
        self.c = contract.EndStone()
        self.c.games = {}
        self.c.start('0x02', 1)

    def report(self, team, red, blue, attempt=1):
        gl.message.sender_address = team
        gl.nondet.exec_prompt = lambda *a, **kw: dict(red=red, blue=blue)
        self.c.report(1, 1, attempt, 'Recorded distances')

    def test_points(self):
        for stones, expected in [([[1, 4, 5], [5]], [2,0]), ([[], [1, 183]], [0,2]),
                                 ([[20],[20]], [0,0]), ([[],[]], [0,0])]:
            self.assertEqual(contract.points(stones), expected)

    def test_tied_end_keeps_hammer(self):
        self.report('0x01', [4], [4])
        self.report('0x02', [4], [4])
        state = json.loads(self.c.game(1))
        self.assertEqual((state['hammer'], state['state']), ('blue', 'DRAW'))

    def test_invalid_ranges(self):
        for red in [[True], [-1], [184], [1]*9, None]:
            with self.assertRaisesRegex(ValueError, 'centimetres'):
                self.report('0x01', red, [])

    def test_eight_disputes_void_game(self):
        for attempt in range(1, 9):
            self.report('0x01', [8], [7], attempt)
            self.report('0x02', [7], [8], attempt)
            for member in ['0x01','0x02']:
                self.assertEqual(json.loads(self.c.game(1))['state'], 'DISPUTED')
                gl.message.sender_address = member
                self.c.reopen(1, 1, attempt)
        state = json.loads(self.c.game(1))
        self.assertEqual((state['state'], state['scores']), ('VOID', [0, 0]))
