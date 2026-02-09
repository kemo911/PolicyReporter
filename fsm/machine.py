from typing import Any

from fsm.state import State
from fsm.transition import Transition


class FiniteStateMachine:
    """A general-purpose deterministic finite state machine.

    Models the formal definition (Q, Σ, q0, F, δ) where:
        Q  - set of states (derived from transitions)
        Σ  - input alphabet
        q0 - initial state
        F  - accepting states (states with non-None output)
        δ  - transition function (built from Transition objects)

    The machine is validated at construction time. Any missing or conflicting
    transitions will raise immediately, rather than failing mid-execution.

    Args:
        initial_state: The starting state (q0).
        alphabet: Set of valid input symbols (Σ).
        transitions: List of Transition rules defining the delta function.

    Raises:
        ValueError: If the configuration is invalid (missing transitions,
            duplicates, empty alphabet, etc).
        TypeError: If arguments are of the wrong type.
    """

    def __init__(
        self,
        initial_state: State,
        alphabet: set[str],
        transitions: list[Transition],
    ):
        if not isinstance(initial_state, State):
            raise TypeError(f"initial_state must be a State, got {type(initial_state).__name__}")
        if not alphabet:
            raise ValueError("Alphabet cannot be empty")

        self._initial_state = initial_state
        self._alphabet = frozenset(alphabet)
        self._delta = self._index_transitions(transitions)
        self._states = self._collect_states(transitions)
        self._validate()

    def _index_transitions(self, transitions: list[Transition]) -> dict[tuple[str, str], State]:
        """Convert transition list into a fast lookup table keyed by (state_name, symbol).

        Raises ValueError on duplicate rules since that would make the FSM non-deterministic.
        """
        delta = {}

        for t in transitions:
            key = (t.source.name, t.symbol)
            if key in delta:
                raise ValueError(
                    f"Duplicate transition for ({t.source.name}, {t.symbol!r}). "
                    f"A deterministic FSM requires exactly one transition per state/symbol pair."
                )
            delta[key] = t.dest

        return delta

    def _collect_states(self, transitions: list[Transition]) -> set[State]:
        """Gather all unique states from the initial state and all transitions."""
        states = {self._initial_state}
        for t in transitions:
            states.add(t.source)
            states.add(t.dest)
        return states

    def _validate(self):
        """Ensure every state has a transition for every symbol in the alphabet.

        A valid DFA needs a complete transition function — every (state, symbol)
        combination must have exactly one defined transition.
        """
        for state in self._states:
            for symbol in self._alphabet:
                if (state.name, symbol) not in self._delta:
                    raise ValueError(
                        f"Incomplete FSM: no transition defined for "
                        f"state {state.name!r} with symbol {symbol!r}. "
                        f"Every state must handle every symbol in the alphabet."
                    )

    def run(self, input_sequence: str) -> Any:
        """Process an input string and return the final state's output.

        Each character is consumed left-to-right, transitioning between states
        according to the delta function. After all input is consumed, the output
        value of the current state is returned.

        Args:
            input_sequence: String of symbols to process. Each character must
                be in the machine's alphabet.

        Returns:
            The output value of the final state.

        Raises:
            ValueError: If the input contains a symbol not in the alphabet,
                or if the final state is not an accepting state.
            TypeError: If input_sequence is not a string.
        """
        if not isinstance(input_sequence, str):
            raise TypeError(f"Input must be a string, got {type(input_sequence).__name__}")

        current = self._initial_state

        for position, symbol in enumerate(input_sequence):
            if symbol not in self._alphabet:
                raise ValueError(
                    f"Unexpected symbol {symbol!r} at position {position}. "
                    f"Valid symbols: {sorted(self._alphabet)}"
                )
            current = self._delta[(current.name, symbol)]

        if not current.is_accepting:
            raise ValueError(
                f"Input ended in non-accepting state {current.name!r}. "
                f"No output value defined for this state."
            )

        return current.output

    @property
    def initial_state(self) -> State:
        return self._initial_state

    @property
    def alphabet(self) -> frozenset[str]:
        return self._alphabet

    @property
    def states(self) -> set[State]:
        return self._states.copy()

    @property
    def accepting_states(self) -> set[State]:
        """The set of final/accepting states (F in the formal definition)."""
        return {s for s in self._states if s.is_accepting}