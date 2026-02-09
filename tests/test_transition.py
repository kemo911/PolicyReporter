import pytest
from fsm.state import State
from fsm.transition import Transition


class TestTransitionCreation:
    def test_basic_transition(self):
        s0 = State("S0")
        s1 = State("S1")
        t = Transition(s0, "1", s1)

        assert t.source == s0
        assert t.symbol == "1"
        assert t.dest == s1

    def test_self_loop_transition(self):
        s0 = State("S0")
        t = Transition(s0, "0", s0)
        assert t.source == t.dest

    def test_repr_shows_useful_info(self):
        t = Transition(State("S0"), "a", State("S1"))
        text = repr(t)
        assert "S0" in text
        assert "S1" in text


class TestTransitionValidation:
    def test_non_state_source_raises(self):
        with pytest.raises(TypeError):
            Transition("not_a_state", "0", State("S1"))

    def test_non_state_dest_raises(self):
        with pytest.raises(TypeError):
            Transition(State("S0"), "0", "not_a_state")

    def test_multi_char_symbol_raises(self):
        with pytest.raises(ValueError):
            Transition(State("S0"), "01", State("S1"))

    def test_empty_symbol_raises(self):
        with pytest.raises(ValueError):
            Transition(State("S0"), "", State("S1"))

    def test_non_string_symbol_raises(self):
        with pytest.raises(ValueError):
            Transition(State("S0"), 0, State("S1"))