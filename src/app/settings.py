import dataclasses


@dataclasses.dataclass
class F0MVSettings:


    MACHINE_STAT_BLOCK_ADDRESS: int
    MACHINE_NAMES_BY_ID:        tuple[str, ...]

    MACHINE_AMOUNT:             int = dataclasses.field(default = 10)

    @staticmethod
    def default():

        return F0MVSettings(
            MACHINE_STAT_BLOCK_ADDRESS = 0x2C1CC0,
            MACHINE_NAMES_BY_ID = (
                "Fire Ball",
                "Sly Joker",
                "Wind Walker",
                "J.B. Crystal",
                "Hot Violet",
                "Falcon MkII",
                "Silver Thunder",
                "The Stingray",
                "Fighting Comet",
                "Jet Vermillion"
            )
        )