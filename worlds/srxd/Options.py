from dataclasses import dataclass

from Options import PerGameCommonOptions, DeathLink, Choice, Range


# class SrxdDLC(OptionSet):
#     """Choose which DLCs should be added to the random pool."""
#     display_name = "Enabled DLCs"
#     default = {}
#     valid_keys = ["Supporter Pack", "Monstercat DLC", "Chillhop DLC"]


class SrxdClearCondition(Choice):
    """
    Sets the clear condition for a song to earn a location check.
    Regardless of setting, you need to clear the song to pass. Failing with or without No Fail on will not count.

    - None: Pass the level.
    - Specific Medal: Earn the specified medal below to pass.
    - Full Combo: Don't break combo to pass.
    - Perfect Full Combo: Get only perfect judgements to pass.
    """
    display_name = "Clear Condition"

    """None"""
    option_none = 0
    """Medal"""
    option_medal = 1
    """Full Combo"""
    option_full_combo = 2
    """Perfect Full Combo"""
    option_perfect_full_combo = 3


class SrxdMedalRequirement(Choice):
    """Sets the medal requirement to earn a location check. Used only with clear condition set to Medal."""
    display_name = "Medal Requirement"

    option_d = 0
    option_d_plus = 1
    option_c = 2
    option_c_plus = 3
    option_b = 4
    option_b_plus = 5
    option_a = 6
    option_a_plus = 7
    option_s = 8
    option_s_plus = 9


class SrxdGoalRequirement(Range):
    """Sets the amount of clears required to unlock access to the boss song."""
    display_name = "Clears Needed to Win"

    range_start = 20
    range_end = 67
    default = 30


@dataclass
class SrxdOptions(PerGameCommonOptions):
    death_link: DeathLink
    clear_condition: SrxdClearCondition
    medal_requirement: SrxdMedalRequirement
    goal_requirement: SrxdGoalRequirement
#     enabled_dlc: SrxdDLC
