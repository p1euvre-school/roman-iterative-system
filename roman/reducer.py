from roman.rules import RULES

def normalize(state):
    for pattern, replacement in RULES:
        if pattern in state:
            new_state = state.replace(pattern, replacement, 1)
            return new_state, True
    return state, False