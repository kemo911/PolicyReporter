from fsm.state import State


class Transition:
    """A single transition rule in a finite state machine.

    Represents one entry in the delta function: when the machine is in
    `source` state and reads `symbol`, it moves to `dest` state.

    Args:
        source: The state this transition originates from.
        symbol: The input symbol that triggers this transition.
        dest: The state the machine moves to.
    """

    def __init__(self, source: State, symbol: str, dest: State):
        if not isinstance(source, State) or not isinstance(dest, State):
            raise TypeError("source and dest must be State instances")
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise ValueError(f"Symbol must be a single character, got {symbol!r}")

        self.source = source
        self.symbol = symbol
        self.dest = dest

    def __repr__(self):
        return f"δ({self.source.name}, {self.symbol!r}) → {self.dest.name}"