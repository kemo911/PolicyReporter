# FSM Generator

A general-purpose finite state machine library in Python. The mod-three problem is implemented as an example consumer of the library.

## Project Structure

```
fsm-generator/
├── fsm/                      # Reusable FSM library
│   ├── __init__.py            # Public API exports
│   ├── state.py               # State representation
│   ├── transition.py          # Transition rules
│   └── machine.py             # FSM engine
├── examples/
│   └── mod_three.py           # Mod-three using the FSM library
├── tests/
│   ├── test_state.py          # State unit tests
│   ├── test_transition.py     # Transition unit tests
│   ├── test_machine.py        # FSM engine tests (uses a simple toggle FSM, not mod-three)
│   └── test_mod_three.py      # Mod-three specific tests
├── pyproject.toml
└── README.md
```

## Setup

Requires **Python 3.10+**.

```bash
# Clone the repo
git clone <repo-url>
cd fsm-generator
```

### Create a virtual environment

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate
```

### Install and run

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest -v

# Run the mod-three demo
python -m examples.mod_three
```

## Design Decisions

**Library vs. example separation**: The `fsm` package has no knowledge of mod-three or binary numbers. It's a standalone library that any developer can import and configure for their own FSM problem. The mod-three logic lives in `examples/` and is just one consumer. This separation means someone could build a protocol validator, a pattern matcher, or any other FSM without modifying the core library.

**Fail early at construction**: The FSM validates its configuration when you build it, not when you call `run()`. If you forgot a transition or added a duplicate, you'll get a clear error immediately. This is a deliberate choice — debugging a misconfigured FSM at runtime (when it's halfway through processing input) is significantly harder than catching it upfront.

**State carries its own output**: Instead of a separate lookup table mapping states to output values, each `State` holds its own output. States without an output value are non-accepting. This keeps the data colocated — you don't need to cross-reference two structures to understand what a state does.

**Tests are split by concern**: The FSM engine tests (`test_machine.py`) use a simple toggle FSM to verify the mechanics work correctly, completely independent of mod-three. The mod-three tests (`test_mod_three.py`) focus on verifying the specific problem. This means if mod-three tests fail, you know the issue is in the configuration, not the engine.

## Assumptions

- **Empty string input is treated as zero**: An empty binary string represents the value 0, so `mod_three("")` returns 0. This is consistent with how binary notation works — no bits means no value.
- **Input is processed left to right (MSB first)**: As specified in the exercise.
- **Single character symbols only**: The library expects each symbol in the alphabet to be exactly one character. This fits the formal definition and keeps the input processing straightforward.

## Testing Approach

The test suite covers:
- **Exercise examples**: All specific inputs/outputs from the exercise document.
- **Small values**: Every number from 0–7 tested individually.
- **Bulk verification**: Numbers 0–99 cross-checked against Python's `%` operator.
- **Edge cases**: Empty input, leading zeros, all-zeros, all-ones, powers of two, large numbers.
- **Invalid input**: Non-binary characters, spaces, letters.
- **FSM reusability**: Same instance called multiple times to confirm no state leaks between runs.
- **Library-level tests**: Construction validation, error handling, different alphabet sizes, non-accepting states.