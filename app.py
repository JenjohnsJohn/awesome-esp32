def levels(states, active_low=False):
    if any(type(state) is not bool for state in states):
        raise ValueError("states must be boolean")
    return [int(not state if active_low else state) for state in states]
