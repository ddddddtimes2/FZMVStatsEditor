import dataclasses

from src.data.core import GBAObject, GBAUInt8, GBAUInt16


@dataclasses.dataclass
class StatBlockFieldMetadata:
    name:              str
    display_name:      str
    data_type:         type
    offset:            int
    min_value:         int
    max_value:         int
    lower_is_better:   bool       = dataclasses.field(default=False)
    idx_in_tuple:      int | None = dataclasses.field(default=None)
    conversion_factor: float      = dataclasses.field(default=1.0)
    unit_name:         str        = dataclasses.field(default="")
    description:       str        = dataclasses.field(default="")


@dataclasses.dataclass
class F0MVMachineStatBlock(GBAObject):

    sizeof = 48

    accelerationRate:       tuple[GBAUInt8, GBAUInt8, GBAUInt8, GBAUInt8] = dataclasses.field(init=False)
    accelerationThresholds: tuple[GBAUInt16, GBAUInt16, GBAUInt16]        = dataclasses.field(init=False)

    hysteresisMinimum:      GBAUInt16 = dataclasses.field(init=False)
    hysteresisMaximum:      GBAUInt16 = dataclasses.field(init=False)
    speedRetention:         GBAUInt16 = dataclasses.field(init=False)

    boostAcceleration:      GBAUInt16 = dataclasses.field(init=False)
    boostTime:              GBAUInt16 = dataclasses.field(init=False)
    boostHysteresisMinimum: GBAUInt16 = dataclasses.field(init=False)
    boostHysteresisMaximum: GBAUInt16 = dataclasses.field(init=False)
    boostSpeedRetention:    GBAUInt16 = dataclasses.field(init=False)

    jump:                   GBAUInt16 = dataclasses.field(init=False)

    BRK_SP:                 GBAUInt16 = dataclasses.field(init=False)
    coastingDeceleration:   GBAUInt8  = dataclasses.field(init=False)
    brakingDeceleration:    GBAUInt8  = dataclasses.field(init=False)

    rotatingRate:           GBAUInt16 = dataclasses.field(init=False)
    turning:                GBAUInt16 = dataclasses.field(init=False)
    blastTurning:           GBAUInt16 = dataclasses.field(init=False)
    LMT_ANG:                GBAUInt8  = dataclasses.field(init=False)
    LMT_DWN:                GBAUInt8  = dataclasses.field(init=False)
    SPN_TIM:                GBAUInt16 = dataclasses.field(init=False)

    strafingSpeed:          GBAUInt16 = dataclasses.field(init=False)

    weightDefense:          GBAUInt8  = dataclasses.field(init=False)
    FUNO:                   GBAUInt8  = dataclasses.field(init=False)
    hp:                     GBAUInt8  = dataclasses.field(init=False)
    POWER:                  GBAUInt8  = dataclasses.field(init=False)

    fields: tuple[StatBlockFieldMetadata, ...] = (

        # ───── Acceleration
        StatBlockFieldMetadata("accelerationRate",       "Acceleration 1",         GBAUInt8,   0,  0,   0xFF, idx_in_tuple=0, conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("accelerationRate",       "Acceleration 2",         GBAUInt8,   1,  0,   0xFF, idx_in_tuple=1, conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("accelerationRate",       "Acceleration 3",         GBAUInt8,   2,  0,   0xFF, idx_in_tuple=2, conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("accelerationRate",       "Acceleration 4",         GBAUInt8,   3,  0,   0xFF, idx_in_tuple=3, conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("accelerationThresholds", "Acceleration thresh. 1", GBAUInt16,  4,  0, 0xFFFF, idx_in_tuple=0, conversion_factor=0.25, unit_name="kmh/frame"),
        StatBlockFieldMetadata("accelerationThresholds", "Acceleration thresh. 2", GBAUInt16,  6,  0, 0xFFFF, idx_in_tuple=1, conversion_factor=0.25, unit_name="kmh/frame"),
        StatBlockFieldMetadata("accelerationThresholds", "Acceleration thresh. 3", GBAUInt16,  8,  0, 0xFFFF, idx_in_tuple=2, conversion_factor=0.25, unit_name="kmh/frame"),

        # ───── Speed
        StatBlockFieldMetadata("hysteresisMaximum", "Speed max.",      GBAUInt16, 10,    0, 0xFFFF,                       conversion_factor=0.25, unit_name="km/h",
                               description="Defined as a range between two km/h values. Speeds are stored in terms of quarters of a km/h (so divide the raw value by 4 to get km/h).\nWhen the machine reaches the maximum, it automatically decelerates until the minimum is reached. Then it accelerates again."),
        StatBlockFieldMetadata("hysteresisMinimum", "Speed min.",      GBAUInt16, 14, 1600,   1880,                       conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("speedRetention",    "Speed retention", GBAUInt16, 12,    1,      4, lower_is_better=True, conversion_factor=0.25, unit_name="kmh/frame",
                               description="Deceleration of the machine after the maximum speed is hit. Stored in quarters of a km/h."),
        StatBlockFieldMetadata("strafingSpeed",     "Strafing speed",  GBAUInt16, 42,  320,    512,                       conversion_factor=0.25, unit_name="km/h",
                               description="Additional speed of the machine because of strafing. Stored in terms of quarters of a km/h (so divide the raw value by 4 to get km/h)."),
        # ───── Boost
        StatBlockFieldMetadata("boostHysteresisMaximum", "Boost max.",         GBAUInt16, 18,    0, 0xFFFF,                       conversion_factor=0.25, unit_name="km/h",
                               description="Defined as a range between two km/h values. Speeds are stored in terms of quarters of a km/h (so divide the raw value by 4 to get km/h).\nMaximum and minimum speed of the machine when boosting. Works the same as normal speed."),
        StatBlockFieldMetadata("boostHysteresisMinimum", "Boost min.",         GBAUInt16, 22, 2080,   2400,                       conversion_factor=0.25, unit_name="km/h"),
        StatBlockFieldMetadata("boostSpeedRetention",    "Boost retention",    GBAUInt16, 20,    1,      6, lower_is_better=True, conversion_factor=0.25, unit_name="kmh/frame",
                               description="Deceleration of the machine after the maximum boost speed is hit. Stored in quarters of a km/h."),
        StatBlockFieldMetadata("boostAcceleration",      "Boost acceleration", GBAUInt16, 16,    8,     48,                       conversion_factor=0.25, unit_name="kmh/frame",
                               description="Acceleration of the machine while boosting. This value is applied per frame. Stored in quarters of a km/h."),
        StatBlockFieldMetadata("boostTime",              "Boost duration",     GBAUInt16, 24,  150,    720,                       conversion_factor=1/60, unit_name="s"),

        # ───── Physical
        StatBlockFieldMetadata("jump",          "Jump",                GBAUInt16, 26, 420, 600,
                               description="Maximum height that the machine reaches when jumping. Unit unknown, but it's proportional to the stat."),
        StatBlockFieldMetadata("weightDefense", "Weight",              GBAUInt8,  44,  36,  96,
                               description="This value is proportional to the time that you have to hold the throttle to get a rocket start. There may be more uses, currently unknown."),
        StatBlockFieldMetadata("FUNO",          "Control loss frames", GBAUInt8,  45,   1,  16, lower_is_better=True, unit_name="frames",
                               description="Number of frames that the player loses control of the machine when it hits another machine."),
        StatBlockFieldMetadata("hp",            "HP",                  GBAUInt8,  46, 128, 255,                       unit_name="HP",
                               description="Health of the machine. It's reduced when the machine hits other machines, walls, etc."),
        StatBlockFieldMetadata("POWER",         "_POWER",              GBAUInt8,  47,   6,  18,),

        # ───── Braking
        StatBlockFieldMetadata("coastingDeceleration", "Coasting decel.", GBAUInt8,  30,  0,   6, lower_is_better=True, conversion_factor=0.25, unit_name="kmh/frame",
                               description="Deceleration of the machine while not pressing the throttle."),
        StatBlockFieldMetadata("brakingDeceleration",  "Braking decel.",  GBAUInt8,  31,  1,  20,                       conversion_factor=0.25, unit_name="kmh/frame",
                               description="Deceleration of the machine while pressing the brake."),
        StatBlockFieldMetadata("BRK_SP",               "_BRK_SP",         GBAUInt16, 28, 96, 640),

        # ───── Turning
        #   rotation conversion:  raw * 360 * 60 / 0x10000 → º/s
        #   angle conversion:     raw * 360 / 256           → º
        StatBlockFieldMetadata("rotatingRate", "Rotation",           GBAUInt16, 32, 96, 768,                       conversion_factor=360 * 60 / 0x10000, unit_name="º/s",
                               description="Rate per frame at which the machine's facing direction changes when the player holds left or right input. 65536 is 360º, 0 is 0º."),
        StatBlockFieldMetadata("turning",      "Grip",               GBAUInt16, 34, 96, 768,                       conversion_factor=360 * 60 / 0x10000, unit_name="º/s",
                               description="Rate at which the machine's momentum direction changes when the player holds left or right input. 65536 is 360º, 0 is 0º."),
        StatBlockFieldMetadata("blastTurning", "Blast turning grip", GBAUInt16, 36, 96, 768,                       conversion_factor=360 * 60 / 0x10000, unit_name="º/s",
                               description="Rate at which the machine's momentum direction changes when the player holds left or right input and spams the throttle button. 65536 is 360º, 0 is 0º."),
        StatBlockFieldMetadata("LMT_ANG",      "Max. angle delta",   GBAUInt8,  38, 0,   64,                       conversion_factor=360 / 256,          unit_name="º",
                               description="Maximum allowed difference between the machine's rotation and momentum direction before losing control. 256 is interpreted as 360º, 0 as 0º. Although a higher angle than 90º (stored as 64) can be set, the game sets a hard limit at that value."),
        StatBlockFieldMetadata("LMT_DWN",      "_LMT_DWN",           GBAUInt8,  39, 0,    8),
        StatBlockFieldMetadata("SPN_TIM",      "_SPN_TIM",           GBAUInt16, 40, 1,   16, lower_is_better=True),
    )

    def __init__(self, address: int):
        super().__init__(address)

        self.accelerationRate       = tuple(field.data_type(address + field.offset) for field in self.fields[0:4])
        self.accelerationThresholds = tuple(field.data_type(address + field.offset) for field in self.fields[4:7])

        for field in self.fields[7:]: self.__setattr__(field.name, field.data_type(address + field.offset))

    def fill(self, data: bytes) -> None:
        for field in self.fields:
            if field.idx_in_tuple is not None:
                self.__getattribute__(field.name)[field.idx_in_tuple].fill(data)
            else:
                self.__getattribute__(field.name).fill(data)

    def serialize(self) -> bytes:
        return b"".join([
            *[field.serialize() for field in self.accelerationRate],
            *[field.serialize() for field in self.accelerationThresholds],
            *[self.__getattribute__(field.name).serialize() for field in sorted(self.fields, key=lambda x: x.offset) if field.idx_in_tuple is None],
        ])

    def is_value_valid(self, value: object, /, stat_idx=0) -> bool:
        if self.fields[stat_idx].idx_in_tuple is None:
            return self.__getattribute__(self.fields[stat_idx].name).is_value_valid(value)
        else:
            return self.__getattribute__(self.fields[stat_idx].name)[self.fields[stat_idx].idx_in_tuple].is_value_valid(value)

    def set_value(self, value: int, /, stat_idx=0):
        if self.fields[stat_idx].idx_in_tuple is None:
            self.__getattribute__(self.fields[stat_idx].name).value = value
        else:
            self.__getattribute__(self.fields[stat_idx].name)[self.fields[stat_idx].idx_in_tuple].value = value

    def get_value(self, /, stat_idx=0):
        if self.fields[stat_idx].idx_in_tuple is None:
            return self.__getattribute__(self.fields[stat_idx].name).value
        else:
            return self.__getattribute__(self.fields[stat_idx].name)[self.fields[stat_idx].idx_in_tuple].value