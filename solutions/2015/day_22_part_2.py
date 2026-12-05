import enum
import re
import sys
import typing

data = sys.stdin.read()

INF = int(10e100)

BOSS_INITIAL_HP, BOSS_DAMAGE = map(int, re.findall(r"\d+", data))


class State(typing.NamedTuple):
    boss_hp: int
    hp: int
    mana: int
    shield_timer: int
    poison_timer: int
    recharge_timer: int


class Spells(enum.Enum):
    MAGIC_MISSILE = 1
    DRAIN = 2
    SHIELD = 3
    POISON = 4
    RECHARGE = 5

    @property
    def cost(self):
        match self:
            case self.MAGIC_MISSILE:
                return 53
            case self.DRAIN:
                return 73
            case self.SHIELD:
                return 113
            case self.POISON:
                return 173
            case self.RECHARGE:
                return 229

    @classmethod
    def available_spells(cls, state: State):
        spells = [cls.MAGIC_MISSILE, cls.DRAIN]
        if state.shield_timer == 0:
            spells.append(cls.SHIELD)
        if state.poison_timer == 0:
            spells.append(cls.POISON)
        if state.recharge_timer == 0:
            spells.append(cls.RECHARGE)
        return [spell for spell in spells if spell.cost <= state.mana]

    def update_state(self, state: State):
        match self:
            case self.MAGIC_MISSILE:
                state = state._replace(boss_hp=state.boss_hp - 4)
            case self.DRAIN:
                state = state._replace(boss_hp=state.boss_hp - 2, hp=state.hp + 2)
            case self.SHIELD:
                assert state.shield_timer == 0
                state = state._replace(shield_timer=state.shield_timer + 6)
            case self.POISON:
                assert state.poison_timer == 0
                state = state._replace(poison_timer=state.poison_timer + 6)
            case self.RECHARGE:
                assert state.recharge_timer == 0
                state = state._replace(recharge_timer=state.recharge_timer + 5)
        state = state._replace(mana=state.mana - self.cost)
        assert state.mana >= 0
        return state


def apply_spells(state: State):
    if state.poison_timer > 0:
        state = state._replace(poison_timer=state.poison_timer - 1, boss_hp=state.boss_hp - 3)
    boss_damage = BOSS_DAMAGE
    if state.shield_timer > 0:
        state = state._replace(shield_timer=state.shield_timer - 1)
        boss_damage -= 7
    if state.recharge_timer > 0:
        state = state._replace(recharge_timer=state.recharge_timer - 1, mana=state.mana + 101)
    return state, boss_damage


def evaluate_turns(state: State) -> int:
    # our turn!
    if state.boss_hp <= 0:
        return 0  # victory

    # boss turn!
    # spells!
    state, boss_damage = apply_spells(state)
    if state.boss_hp <= 0:
        return 0  # victory
    # attack
    state = state._replace(hp=state.hp - boss_damage)
    if state.hp <= 0:
        return INF  # lose

    # my next turn
    # spells!
    state, _ = apply_spells(state)
    if state.boss_hp <= 0:
        return 0  # victory

    return play(state)


MEMORY: dict[State, int] = {}


def play(state: State) -> int:
    """Player choose action"""
    if state in MEMORY:
        return MEMORY[state]

    state = state._replace(hp=state.hp - 1)
    if state.hp <= 0:
        return INF  # lose

    available_spells = Spells.available_spells(state)
    if len(available_spells) == 0:
        return INF  # no action, we loose

    minimum_mana_spent: int = INF
    for spell in available_spells:
        new_state = spell.update_state(state)
        mana_spent = spell.cost + evaluate_turns(new_state)
        minimum_mana_spent = min(mana_spent, minimum_mana_spent)

    MEMORY[state] = minimum_mana_spent
    return minimum_mana_spent


initial_state = State(
    boss_hp=BOSS_INITIAL_HP,
    hp=50,
    mana=500,
    shield_timer=0,
    poison_timer=0,
    recharge_timer=0,
)

print(play(initial_state))
