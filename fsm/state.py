class State:
    """A single state within a finite state machine.

    Args:
        name: Identifier for this state (e.g. "S0", "locked", "error").
        output: Value returned if this is the final state after processing.
            If None, the state is considered non-accepting.
    """

    def __init__(self, name: str, output=None):
        if not name:
            raise ValueError("State name cannot be empty")

        self.name = name
        self.output = output

    @property
    def is_accepting(self) -> bool:
        return self.output is not None

    def __repr__(self):
        if self.is_accepting:
            return f"State({self.name!r}, output={self.output!r})"
        return f"State({self.name!r})"

    def __eq__(self, other):
        if not isinstance(other, State):
            return NotImplemented
        return self.name == other.name

    def __hash__(self):
        return hash(self.name)