"""Mod-Three: computes remainder of a binary number divided by three using an FSM.

This is an example consumer of the fsm library, demonstrating how to configure
a finite state machine for a specific problem. The FSM processes each bit from
most significant to least significant, tracking the running remainder.

Based on the formal definition:
    Q  = {S0, S1, S2}
    Σ  = {0, 1}
    q0 = S0
    F  = {S0, S1, S2}
    δ  = see transition table below
"""

from fsm import FiniteStateMachine, State, Transition


def build_mod_three_fsm() -> FiniteStateMachine:
    """Configure and return an FSM that computes binary mod 3.

    State mapping:
        S0 → remainder 0
        S1 → remainder 1
        S2 → remainder 2

    Transition table (δ):
        δ(S0, 0) = S0    δ(S0, 1) = S1
        δ(S1, 0) = S2    δ(S1, 1) = S0
        δ(S2, 0) = S1    δ(S2, 1) = S2
    """
    s0 = State("S0", output=0)
    s1 = State("S1", output=1)
    s2 = State("S2", output=2)

    transitions = [
        Transition(s0, "0", s0),
        Transition(s0, "1", s1),
        Transition(s1, "0", s2),
        Transition(s1, "1", s0),
        Transition(s2, "0", s1),
        Transition(s2, "1", s2),
    ]

    return FiniteStateMachine(
        initial_state=s0,
        alphabet={"0", "1"},
        transitions=transitions,
    )


def mod_three(binary_string: str) -> int:
    """Compute the remainder of a binary number divided by three.

    Args:
        binary_string: A string of '0' and '1' characters representing an
            unsigned binary integer (MSB first). Empty string is treated as 0.

    Returns:
        The remainder (0, 1, or 2).

    Examples:
        >>> mod_three("1101")  # 13 % 3
        1
        >>> mod_three("1110")  # 14 % 3
        2
        >>> mod_three("1111")  # 15 % 3
        0
    """
    fsm = build_mod_three_fsm()
    return fsm.run(binary_string)


if __name__ == "__main__":
    samples = [
        ("0", 0),
        ("1", 1),
        ("10", 2),
        ("11", 3),
        ("110", 6),
        ("1010", 10),
        ("1101", 13),
        ("1110", 14),
        ("1111", 15),
    ]

    print("Mod-Three FSM Demo")
    print("-" * 45)

    for binary, decimal in samples:
        result = mod_three(binary)
        expected = decimal % 3
        status = "PASS" if result == expected else "FAIL"
        print(f"  [{status}]  {binary:>8s}  (dec {decimal:>3d})  mod 3 = {result}")