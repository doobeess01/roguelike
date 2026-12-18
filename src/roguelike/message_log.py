from copy import deepcopy
from .text import Styled


class Message:
    def __init__(self, text: Styled):
        self.text = text
        self.count = 1
    def __eq__(self, other: object):
        if isinstance(other, Message):
            return self.text == other.text
        return False
    @property
    def text_with_count(self):
        if self.count > 1:
            modified_text = deepcopy(self.text)
            modified_text.content.append(f' (x{self.count})')
            return modified_text
        return self.text


class MessageLog:
    def __init__(self):
        self.messages: list[Message] = []

    def log(self, text: str, fg: tuple[int,int,int] = (255,255,255), bg: tuple[int,int,int] = (0,0,0)):
        self.styled_log(Styled(text, fg=fg, bg=bg))

    def styled_log(self, text: Styled):
        message = Message(text)
        if self.messages:
            if message == self.messages[-1]:
                self.messages[-1].count += 1
                return
        self.messages.append(message)

    def get_latest_messages(self, rows: int):
        n_messages = len(self.messages)
        return self.messages[n_messages-rows:] if rows < n_messages else self.messages