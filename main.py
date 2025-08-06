import numpy as np


class TransitionMatrix:

    def __init__(self, possible_states: list[str], transition_matrix: np.ndarray[float]) -> None:
        self._states = possible_states
        self._transition_matrix = transition_matrix

    def _is_state_valid(self, state: str) -> bool:
        return state in self._states

    def transition_probability(self, current_state: str, next_state: str) -> float:
        if not self._is_state_valid(current_state):
            raise ValueError(f"{current_state} not a valid current state.")
        if not self._is_state_valid(next_state):
            raise ValueError(f"{next_state} not a valid next state.")
        current_state_index = self._states.index(current_state)
        next_state_index = self._states.index(next_state)
        return self._transition_matrix[current_state_index][next_state_index]


class MarkovChain:

    def __init__(self, possible_states: list[str], transition_matrix: TransitionMatrix) -> None:

        self._states: list[str] = possible_states
        self._transition_matrix: TransitionMatrix = transition_matrix
        self._current_state: str | None = None
        self._state_history: list[str] = []

    def _get_next_state(self, current_state: str) -> str:
        probabilities = [
            self._transition_matrix.transition_probability(current_state, next_state) for next_state in self._states
        ]
        return np.random.choice(a=self._states, p=probabilities)

    def run(self, initial_state: str, steps: int) -> None:
        current_state = initial_state
        self._state_history.append(current_state)
        for _ in range(steps):
            current_state = self._get_next_state(current_state)
            self._state_history.append(current_state)


if __name__ == "__main__":

    s = ["A", "B"]

    tm = TransitionMatrix(s, np.array([[0.6, 0.4], [0.6, 0.4]]))

    mc = MarkovChain(s, tm)

    mc.run("A", 100000)

    print("breakpoint")
