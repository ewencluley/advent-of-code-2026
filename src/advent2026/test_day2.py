from unittest import TestCase

from advent2026 import day2


class Test(TestCase):
  def test_execute_empty_program(self):
    assert day2.execute([]) == 0

  def test_execute_example1_program(self):
    assert day2.execute(list("obbvb".strip())) == 16

  def test_execute_example2_program(self):
    assert day2.execute(list("roygbv".strip())) == 11

  def test_execute_example3_program(self):
    assert day2.execute(list("vbgyor".strip())) == 30

  def test_execute_example4_program(self):
    assert day2.execute(list("vvvvvv".strip())) == 35

  def test_execute_program_starting_on_r(self):
    assert day2.execute(list("r".strip())) == 6

  def test_optimised_execute_example1_program(self):
    optimised = day2.rearrange(list("vrvbvg".strip()))
    assert optimised == list("rvvvbg")
    assert day2.execute(optimised) == 33

  def test_optimised_execute_example2_program(self):
    optimised = day2.rearrange(list("groovyyoyo".strip()))
    assert day2.execute(optimised) == 55

  def test_optimised_execute_example3_program(self):
    optimised = day2.rearrange(list("roygbvroygbvroygbv".strip()))
    assert day2.execute(optimised) == 103
