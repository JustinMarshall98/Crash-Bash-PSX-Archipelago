import typing

from dataclasses import dataclass

@dataclass
class Constants:
    # CRASH BASH constants!
    GAME_NAME: str = "Crash Bash"

    VICTORY_ITEM_ID: int = 0x01
    VICTORY_ITEM_NAME: str = "Crash Bashed"
    VICTORY_LOCATION_NAME: str = "Crash Bashed"
    VICTORY_LOCATION_ID: int = 0x0C

    ADVENTURE_MODE_VERIFICATION_OFFSET: int = 0x5A671
    CURRENT_ROOM_OFFSET: int = 0x5a648
    CURRENT_CHALLENGE_TYPE_OFFSET: int = 0x5a646 #0x14 = Trophy, 0x44 Gem, 0x84 Crystal, 0x24 Gold Relic, 0x2C Platinum Relic
    BONUS_APPLICATION_OFFSET: int = 0xAE3F0
    COUNTDOWN_STATE_OFFSET: int = 0x5a645 #0x10 means active
    ROUND_WINS_OFFSET: int = 0x5a6E0 # first byte is p1, next byte is p2, etc

    WARP_2_OFFSET: int = 0x5A781
    WARP_3_OFFSET: int = 0x5A793
    WARP_4_OFFSET: int = 0x5A786
    WARP_5_OFFSET: int = 0x5A79C
    TROPHY_COUNT_OFFSET: int = 0x5A782
    GEM_COUNT_OFFSET: int = 0x5A783
    CRYSTAL_COUNT_OFFSET: int = 0x5A784
    GOLD_RELIC_COUNT_OFFSET: int = 0x5A787
    PLAT_RELIC_COUNT_OFFSET: int = 0x5A788

    TROPHY_LOCATION_OFFSET: int = 0x5A6F8
    GEM_LOCATION_OFFSET: int = 0x5A73A
    CRYSTAL_LOCATION_OFFSET: int = 0x5A75B
    GOLD_RELIC_LOCATION_OFFSET: int = 0x5A719 # Note that Platinum Relic locations in game use the same offset as gold
    PLAT_RELIC_LOCATION_OFFSET: int = 0x100 # But for AP, Platinum Relic locations need separate ID's
    PAPU_PUMMEL_LOCATION_OFFSET: int = 0x5A780
    BIG_BAD_FOX_LOCATION_OFFSET: int = 0x5A785
    BEARMINATOR_LOCATION_OFFSET: int = 0x5A792
    OXIDE_RIDE_LOCATION_OFFSET: int = 0x5A79B

    BALLISTIX_LIVES_OFFSET_P1: int = 0x09d57c
    BALLISTIX_LIVES_OFFSET_P2: int = 0x09D5E8
    BALLISTIX_LIVES_OFFSET_P3: int = 0x09D654
    BALLISTIX_LIVES_OFFSET_P4: int = 0x09D6C0

    CRATE_BASH_HEALTH_OFFSET_P1: int = 0x09D562
    CRATE_BASH_HEALTH_OFFSET_P2: int = 0x09D5CE
    CRATE_BASH_HEALTH_OFFSET_P3: int = 0x09D63A
    CRATE_BASH_HEALTH_OFFSET_P4: int = 0x09D6A6

    WARP_1_ITEM_ID: int = 0x02
    WARP_2_ITEM_ID: int = 0x03
    WARP_3_ITEM_ID: int = 0x04
    WARP_4_ITEM_ID: int = 0x05
    WARP_5_ITEM_ID: int = 0x06
    TROPHY_ITEM_ID: int = 0x07
    GEM_ITEM_ID: int = 0x08
    CRYSTAL_ITEM_ID: int = 0x09
    GOLD_RELIC_ITEM_ID: int = 0x0A
    PLAT_RELIC_ITEM_ID: int = 0x0B
    BALLISTIX_BUFF_ID: int = 0x10
    CRATE_BASH_BUFF_ID: int = 0x11
    POLAR_PUSH_BUFF_ID: int = 0x12
    POGO_PANDEMONIUM_BUFF_ID: int = 0x13
    TANK_WARS_BUFF_ID: int = 0x14
    MEDIEVAL_MAYHEM_BUFF_ID: int = 0x15
    CRASH_DASH_BUFF_ID: int = 0x16
    BOSSES_BUFF_ID: int = 0x17

    TROPHY_ITEM_NAME: str = "Trophy"
    GEM_ITEM_NAME: str = "Gem"
    CRYSTAL_ITEM_NAME: str = "Crystal"
    GOLD_RELIC_ITEM_NAME: str = "Gold Relic"
    PLAT_RELIC_ITEM_NAME: str = "Platinum Relic"
    BALLISTIX_BUFF_NAME: str = "Progressive Ballistix Buff"
    CRATE_BASH_BUFF_NAME: str = "Progressive Crate Bash Buff"
    POLAR_PUSH_BUFF_NAME: str = "Progressive Polar Push Buff"
    POGO_PANDEMONIUM_BUFF_NAME: str = "Progressive Pogo Pandemonium Buff"
    TANK_WARS_BUFF_NAME: str = "Progressive Tank Wars Buff"
    MEDIEVAL_MAYHEM_BUFF_NAME: str = "Progressive Medieval Mayhem Buff"
    CRASH_DASH_BUFF_NAME: str = "Progressive Crash Dash Buff"
    BOSSES_BUFF_NAME: str = "Progressive Bosses Buff"

    TROPHY_ROUNDS_ROM_OFFSET: int = 0x5052FFC

    GENERATED_WITH_KEY: str = "k"
    GAME_OPTIONS_KEY: str = "g"