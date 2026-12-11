from abc import ABC, abstractclassmethod

from ..item.armor import Armor
from ..item.weapon import Weapon

class StarterKitFactory(ABC):

    @abstractclassmethod
    def create_weapon(self) -> Weapon: ...

    @abstractclassmethod
    def create_armor(self) -> Armor: ...