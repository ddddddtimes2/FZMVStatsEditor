from src.data.f0mv.stat_block import F0MVMachineStatBlock
from src.app.settings import F0MVSettings



class F0MVStatBlockDataModel:

    settings:    F0MVSettings = F0MVSettings.default()

    rom_path:    str          = None
    rom_data:    bytearray    = None

    stat_blocks: list[F0MVMachineStatBlock]

    def __init__(self):
        ...