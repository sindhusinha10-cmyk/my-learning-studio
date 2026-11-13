import copy
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'examples'))
import toy_chain


class ToyChainTests(unittest.TestCase):
    def test_edit_breaks_link(self):
        blocks = toy_chain.make_demo()
        self.assertTrue(toy_chain.links_match(blocks))
        blocks[0]['message'] = 'changed'
        self.assertFalse(toy_chain.links_match(blocks))

    def test_attacker_can_recompute_link_in_this_toy(self):
        blocks = toy_chain.make_demo()
        blocks[0]['message'] = 'changed'
        blocks[1]['previous_hash'] = toy_chain.digest(blocks[0])
        self.assertTrue(toy_chain.links_match(blocks))

    def test_serialization_is_stable_for_key_order(self):
        block = toy_chain.make_demo()[0]
        reordered = dict(reversed(list(copy.deepcopy(block).items())))
        self.assertEqual(toy_chain.digest(block), toy_chain.digest(reordered))


if __name__ == '__main__':
    unittest.main()
