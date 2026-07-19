from enum import Enum

class RankOrder(Enum):
    DOMAIN = 0
    KINGDOM = 1
    PHYLUM = 2
    CLASS = 3
    ORDER = 4
    FAMILY = 5
    GENUS = 6
    SPECIES = 7

    def __init__(self, rank):
        self.rank = rank

print(RankOrder.DOMAIN)

