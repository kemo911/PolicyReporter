import pytest
from examples.mod_three import mod_three, build_mod_three_fsm


class TestModThreeExerciseExamples:
    """Verify the exact examples provided in the exercise document."""

    def test_thirteen(self):
        # "Applied to binary string representing thirteen"
        assert mod_three("1101") == 1

    def test_fourteen(self):
        assert mod_three("1110") == 2

    def test_fifteen(self):
        assert mod_three("1111") == 0

    def test_walkthrough_example_1(self):
        # Exercise Example 1: "110" = 6, expected 0
        assert mod_three("110") == 0

    def test_walkthrough_example_2(self):
        # Exercise Example 2: "1010" = 10, expected 1
        assert mod_three("1010") == 1


class TestModThreeSmallValues:
    def test_zero(self):
        assert mod_three("0") == 0

    def test_one(self):
        assert mod_three("1") == 1

    def test_two(self):
        assert mod_three("10") == 2

    def test_three(self):
        assert mod_three("11") == 0

    def test_four(self):
        assert mod_three("100") == 1

    def test_five(self):
        assert mod_three("101") == 2

    def test_six(self):
        assert mod_three("110") == 0

    def test_seven(self):
        assert mod_three("111") == 1


class TestModThreeBulk:
    """Cross-check FSM results against Python's modulo operator for confidence."""

    def test_first_hundred_values(self):
        for decimal in range(100):
            binary = bin(decimal)[2:]
            result = mod_three(binary)
            expected = decimal % 3
            assert result == expected, (
                f"mod_three({binary!r}) returned {result}, "
                f"expected {expected} (decimal {decimal})"
            )


class TestModThreeEdgeCases:
    def test_empty_string_treated_as_zero(self):
        """Empty input = no bits = 0, and 0 mod 3 = 0."""
        assert mod_three("") == 0

    def test_leading_zeros_dont_change_result(self):
        assert mod_three("001101") == mod_three("1101")
        assert mod_three("0000001") == mod_three("1")
        assert mod_three("000") == 0

    def test_all_zeros(self):
        assert mod_three("0000000") == 0

    def test_all_ones(self):
        # 111 = 7, mod 3 = 1
        assert mod_three("111") == 1
        # 1111 = 15, mod 3 = 0
        assert mod_three("1111") == 0
        # 11111 = 31, mod 3 = 1
        assert mod_three("11111") == 1

    def test_powers_of_two(self):
        """2^n mod 3 cycles: 2, 1, 2, 1, ..."""
        for exp in range(1, 12):
            binary = "1" + "0" * exp
            expected = (2 ** exp) % 3
            assert mod_three(binary) == expected

    def test_large_binary_string(self):
        """Verify the FSM handles longer inputs correctly."""
        big_number = 123456789
        binary = bin(big_number)[2:]
        assert mod_three(binary) == big_number % 3


class TestModThreeInvalidInput:
    def test_non_binary_character_raises(self):
        with pytest.raises(ValueError):
            mod_three("102")

    def test_letters_raise(self):
        with pytest.raises(ValueError):
            mod_three("abc")

    def test_space_in_input_raises(self):
        with pytest.raises(ValueError):
            mod_three("1 0 1")


class TestModThreeFSMReuse:
    def test_single_instance_multiple_calls(self):
        """Build once, run many times — FSM should be stateless between runs."""
        fsm = build_mod_three_fsm()
        assert fsm.run("1101") == 1
        assert fsm.run("1110") == 2
        assert fsm.run("1111") == 0
        assert fsm.run("0") == 0
        assert fsm.run("") == 0