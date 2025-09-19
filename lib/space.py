from datetime import date 
from decimal import Decimal 

class Space: 
    
    def __init__(self, id, name, description, price_per_night: Decimal, available_from: date, available_until: date, location,user_id): 
        self.id = id 
        self.name = name
        self.description = description
        self.price_per_night = price_per_night
        self.available_from = available_from
        self.available_until = available_until
        self.location = location 
        self.user_id = user_id

    def __eq__(self, other): 
        return self.__dict__ == other.__dict__


    def __repr__(self):
        return f"Space({self.name}, {self.description}, {self.price_per_night}, {self.available_from}, {self.available_until}, {self.location}, {self.user_id})"
