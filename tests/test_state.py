import pytest
from fsm.state import State


class TestStateCreation:
    def test_basic_state(self):
        state = State("S0")
        assert state.name == "S0"
        assert state.output is None

    def test_state_with_output(self):
        state = State("S0", output=0)
        assert state.name == "S0"
        assert state.output == 0

    def test_state_with_string_output(self):
        state = State("found", output="match")
        assert state.output == "match"

    def test_empty_name_raises(self):
        with pytest.raises(ValueError):
            State("")


class TestStateAccepting:
    def test_state_with_output_is_accepting(self):
        assert State("S0", output=0).is_accepting is True

    def test_state_without_output_is_not_accepting(self):
        assert State("S0").is_accepting is False

    def test_zero_output_is_still_accepting(self):
        """Output value of 0 is valid and should still mark state as accepting."""
        assert State("S0", output=0).is_accepting is True


class TestStateEquality:
    def test_same_name_means_equal(self):
        assert State("S0") == State("S0")

    def test_different_name_means_not_equal(self):
        assert State("S0") != State("S1")

    def test_works_in_sets(self):
        states = {State("S0"), State("S0"), State("S1")}
        assert len(states) == 2

    def test_works_as_dict_key(self):
        mapping = {State("S0"): "zero"}
        assert mapping[State("S0")] == "zero"

    def test_not_equal_to_non_state(self):
        assert State("S0") != "S0"


class TestStateRepr:
    def test_non_accepting_repr(self):
        state = State("S0")
        assert repr(state) == "State('S0')"

    def test_accepting_repr_with_int(self):
        state = State("S0", output=0)
        assert repr(state) == "State('S0', output=0)"

    def test_accepting_repr_with_string(self):
        state = State("found", output="match")
        assert repr(state) == "State('found', output='match')"