from typing import List, Tuple


class RollingMemory:
    """
    Ultra-light rolling memory keeping last N user/assistant turns.
    Stored as list of (role, content).
    """

    def __init__(self, max_turns: int = 6):
        self.max_turns = max_turns
        self._buf: List[Tuple[str, str]] = []

    def add(self, role: str, content: str) -> None:
        self._buf.append((role, content))
        # Keep last N items
        if len(self._buf) > self.max_turns * 2:
            self._buf = self._buf[-self.max_turns * 2 :]

    def to_langchain_messages(self) -> List[dict]:
        """
        Convert to LC messages (simple dict format used by ChatOpenAI).
        """
        msgs = []
        for role, content in self._buf:
            if role == "user":
                msgs.append({"role": "user", "content": content})
            else:
                msgs.append({"role": "assistant", "content": content})
        return msgs
