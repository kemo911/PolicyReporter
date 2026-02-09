import pytest
from fsm import FiniteStateMachine, State, Transition


def _build_toggle_fsm():
    """Simple two-state FSM: toggles on '1', stays on '0'.
    Used to test FSM mechanics without coupling to mod-three logic."""
    off = State("off", output="OFF")
    on = State("on", output="ON")
    return FiniteStateMachine(
        initial_state=off,
        alphabet={"0", "1"},
        transitions=[
            Transition(off, "0", off),
            Transition(off, "1", on),
            Transition(on, "0", on),
            Transition(on, "1", off),
        ],
    )


class TestFSMConstruction:
    def test_valid_fsm_builds_without_error(self):
        fsm = _build_toggle_fsm()
        assert fsm.initial_state.name == "off"

    def test_alphabet_is_stored(self):
        fsm = _build_toggle_fsm()
        assert fsm.alphabet == frozenset({"0", "1"})

    def test_states_are_collected(self):
        fsm = _build_toggle_fsm()
        names = {s.name for s in fsm.states}
        assert names == {"off", "on"}

    def test_accepting_states_identified(self):
        """All states in the toggle FSM have output, so all should be accepting."""
        fsm = _build_toggle_fsm()
        assert len(fsm.accepting_states) == 2

    def test_accepting_states_excludes_non_accepting(self):
        accept = State("accept", output="yes")
        reject = State("reject")  # no output
        fsm = FiniteStateMachine(
            initial_state=accept,
            alphabet={"0"},
            transitions=[
                Transition(accept, "0", reject),
                Transition(reject, "0", accept),
            ],
        )
        assert fsm.accepting_states == {accept}
        assert reject not in fsm.accepting_states

    def test_duplicate_transition_rejected(self):
        s0 = State("S0", output=0)
        with pytest.raises(ValueError, match="Duplicate"):
            FiniteStateMachine(
                initial_state=s0,
                alphabet={"0", "1"},
                transitions=[
                    Transition(s0, "0", s0),
                    Transition(s0, "0", s0),
                    Transition(s0, "1", s0),
                ],
            )

    def test_missing_transition_rejected(self):
        s0 = State("S0", output=0)
        s1 = State("S1", output=1)
        with pytest.raises(ValueError, match="no transition"):
            FiniteStateMachine(
                initial_state=s0,
                alphabet={"0", "1"},
                transitions=[
                    Transition(s0, "0", s0),
                    Transition(s0, "1", s1),
                    # s1 is missing transitions for both "0" and "1"
                ],
            )

    def test_non_state_initial_state_rejected(self):
        with pytest.raises(TypeError, match="must be a State"):
            FiniteStateMachine(
                initial_state="S0",
                alphabet={"0", "1"},
                transitions=[],
            )

    def test_empty_alphabet_rejected(self):
        s0 = State("S0", output=0)
        with pytest.raises(ValueError, match="empty"):
            FiniteStateMachine(
                initial_state=s0,
                alphabet=set(),
                transitions=[],
            )


class TestFSMExecution:
    def test_empty_input_returns_initial_state_output(self):
        fsm = _build_toggle_fsm()
        assert fsm.run("") == "OFF"

    def test_single_transition(self):
        fsm = _build_toggle_fsm()
        assert fsm.run("1") == "ON"

    def test_multiple_transitions(self):
        fsm = _build_toggle_fsm()
        assert fsm.run("11") == "OFF"
        assert fsm.run("111") == "ON"

    def test_staying_in_same_state(self):
        fsm = _build_toggle_fsm()
        assert fsm.run("0") == "OFF"
        assert fsm.run("00000") == "OFF"

    def test_same_instance_works_across_multiple_runs(self):
        """FSM should reset to initial state on each run call."""
        fsm = _build_toggle_fsm()
        assert fsm.run("1") == "ON"
        assert fsm.run("") == "OFF"
        assert fsm.run("11") == "OFF"


class TestFSMErrorHandling:
    def test_invalid_symbol_raises(self):
        fsm = _build_toggle_fsm()
        with pytest.raises(ValueError, match="Unexpected symbol"):
            fsm.run("2")

    def test_invalid_symbol_midway_raises(self):
        fsm = _build_toggle_fsm()
        with pytest.raises(ValueError, match="position 2"):
            fsm.run("10x1")

    def test_non_string_input_raises(self):
        fsm = _build_toggle_fsm()
        with pytest.raises(TypeError, match="must be a string"):
            fsm.run(101)

    def test_none_input_raises(self):
        fsm = _build_toggle_fsm()
        with pytest.raises(TypeError, match="must be a string"):
            fsm.run(None)

    def test_non_accepting_final_state_raises(self):
        accept = State("accept", output="yes")
        reject = State("reject")  # non-accepting, no output

        fsm = FiniteStateMachine(
            initial_state=accept,
            alphabet={"a", "b"},
            transitions=[
                Transition(accept, "a", accept),
                Transition(accept, "b", reject),
                Transition(reject, "a", accept),
                Transition(reject, "b", reject),
            ],
        )

        assert fsm.run("a") == "yes"
        with pytest.raises(ValueError, match="non-accepting"):
            fsm.run("b")


class TestFSMWithLargerAlphabet:
    """Verify the library isn't accidentally hardcoded to binary."""

    def test_three_symbol_alphabet(self):
        s0 = State("start", output="ok")
        fsm = FiniteStateMachine(
            initial_state=s0,
            alphabet={"a", "b", "c"},
            transitions=[
                Transition(s0, "a", s0),
                Transition(s0, "b", s0),
                Transition(s0, "c", s0),
            ],
        )
        assert fsm.run("abcabc") == "ok"

    def test_single_symbol_alphabet(self):
        s0 = State("even", output=0)
        s1 = State("odd", output=1)
        fsm = FiniteStateMachine(
            initial_state=s0,
            alphabet={"x"},
            transitions=[
                Transition(s0, "x", s1),
                Transition(s1, "x", s0),
            ],
        )
        assert fsm.run("") == 0
        assert fsm.run("x") == 1
        assert fsm.run("xx") == 0
        assert fsm.run("xxx") == 1