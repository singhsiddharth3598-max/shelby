from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass
class ConversationSession:
    session_id: str
    started_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    turns: int = 0

    def record_turn(self):
        self.turns += 1
