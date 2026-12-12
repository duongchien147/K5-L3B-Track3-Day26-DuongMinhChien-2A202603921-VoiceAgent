"""Quản lý trạng thái im lặng của người dùng (bài nâng cao D)."""

from __future__ import annotations

from dataclasses import dataclass

IDLE_PROMPT_VI = "Bạn còn câu hỏi nào khác về Elite Fitness không ạ?"
IDLE_GOODBYE_VI = "Cảm ơn bạn đã trò chuyện, hẹn gặp lại bạn nhé!"


@dataclass
class IdleHandler:
    """Theo dõi số lần người dùng im lặng liên tiếp: lần 1 nhắc, lần 2 chào kết thúc."""

    idle_count: int = 0
    prompt_message: str = IDLE_PROMPT_VI
    goodbye_message: str = IDLE_GOODBYE_VI

    def reset(self) -> None:
        self.idle_count = 0

    def next_action(self) -> tuple[str, bool]:
        """Trả về ``(câu_nói, should_end)`` khi người dùng quá thời gian im lặng."""
        self.idle_count += 1
        if self.idle_count == 1:
            return self.prompt_message, False
        return self.goodbye_message, True
