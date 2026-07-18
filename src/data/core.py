import abc
import dataclasses
import struct

from src.data.parse import UInt8, UInt32, UInt16


@dataclasses.dataclass
class GBAObject(abc.ABC):

    address:   int
    sizeof:    int  = dataclasses.field(init=False)
    is_filled: bool = dataclasses.field(init=False, default=False)

    @abc.abstractmethod
    def fill(self, data: bytes) -> None:
        self.is_filled = True

    @abc.abstractmethod
    def serialize(self) -> bytes: ...

    def parse(self, fmt: str, data: bytes, address: int):
        if fmt in {UInt8, UInt16, UInt32}:
            return struct.unpack_from(fmt, data, address)[0]
        
        raise NotImplementedError(f"Unsupported format: {fmt}")

    @abc.abstractmethod
    def is_value_valid(self, value: object) -> bool: ...


@dataclasses.dataclass()
class GBANumeric(GBAObject, abc.ABC):

    value: int = dataclasses.field(init=False, default=None)

    def is_value_valid(self, value: object) -> bool:
        return isinstance(value, int)

@dataclasses.dataclass
class GBAUInt8(GBANumeric):
    
    sizeof = 1

    def fill(self, data: bytes) -> None:
        super().fill(data)
        self.value = self.parse(UInt8, data, self.address)

    def serialize(self) -> bytes:
        return bytes([self.value])

    def is_value_valid(self, value: object) -> bool:
        return super().is_value_valid(value) and 0 <= value < 256


@dataclasses.dataclass
class GBAUInt16(GBANumeric):
    
    sizeof = 2

    def fill(self, data: bytes) -> None:
        super().fill(data)
        self.value = self.parse(UInt16, data, self.address)

    def serialize(self) -> bytes:
        return bytes([
            self.value      & 0xFF,
            self.value >> 8 & 0xFF,
        ])

    def is_value_valid(self, value: object) -> bool:
        return super().is_value_valid(value) and 0 <= value < 65536



@dataclasses.dataclass
class GBAUInt32(GBANumeric):
    
    sizeof = 4

    def fill(self, data: bytes) -> None:
        super().fill(data)
        self.value = self.parse(UInt32, data, self.address)

    def serialize(self) -> bytes:
        return bytes([
            self.value       & 0xFF,
            self.value >>  8 & 0xFF,
            self.value >> 16 & 0xFF,
            self.value >> 24 & 0xFF,
        ])

    def is_value_valid(self, value: object) -> bool:
        return super().is_value_valid(value) and 0 <= value < 4294967296