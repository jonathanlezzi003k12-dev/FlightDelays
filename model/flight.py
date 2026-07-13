from dataclasses import dataclass
from model.airport import Airport


@dataclass
class Flight:
    ORIGIN_AIRPORT_ID: Airport
    DESTINATION_AIRPORT_ID:Airport
    peso:int



    def __hash__(self):
        return hash(self.ORIGIN_AIRPORT_ID+self.DESTINATION_AIRPORT_ID)

