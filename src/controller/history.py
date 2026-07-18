import abc

from src.data.f0mv.stat_block import F0MVMachineStatBlock


class HistoryCommand(abc.ABC):

    @abc.abstractmethod
    def apply(self, state: object) -> object: ...

    @abc.abstractmethod
    def revert(self, state: object) -> object: ...


class SetStatCommand(HistoryCommand):

    machine_id: int
    stat_id:    int
    old_value:  int
    new_value:  int

    def __init__(self, machine_id: int, stat_id: int, old_value: int, new_value: int):
        self.machine_id = machine_id
        self.stat_id    = stat_id
        self.old_value  = old_value
        self.new_value  = new_value

    def apply(self, state: list[F0MVMachineStatBlock]) -> list[F0MVMachineStatBlock]:
        state[self.machine_id].set_value(self.new_value, stat_idx=self.stat_id)
        return state

    def revert(self, state: list[F0MVMachineStatBlock]) -> list[F0MVMachineStatBlock]:
        state[self.machine_id].set_value(self.old_value, stat_idx=self.stat_id)
        return state


class HistoryController:

    max_commands: int = 100

    def __init__(self):
        self.history:     list[HistoryCommand] = []
        self.next_command_idx: int = 0

    def add_command(self, command: HistoryCommand):
        if self.next_command_idx != len(self.history):
            self.history = self.history[:self.next_command_idx] + [command]
            self.next_command_idx += 1

        elif len(self.history) == self.max_commands:
            self.history = self.history[1:] + [command]

        else:
            self.history.append(command)
            self.next_command_idx += 1

    def can_undo(self): return self.next_command_idx > 0
    def can_redo(self): return self.next_command_idx < len(self.history)

    def undo(self, state: object) -> object:
        if self.can_undo():
            self.next_command_idx -= 1
            return self.history[self.next_command_idx].revert(state)

        return state

    def redo(self, state: object) -> object:
        if self.can_redo():
            state = self.history[self.next_command_idx].apply(state)
            self.next_command_idx += 1
            return state

        return state





