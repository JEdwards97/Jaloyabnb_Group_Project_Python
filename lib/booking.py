from datetime import date 

class Booking(): 
    def __init__(self, id, space_id, user_id, booking_date: date, is_confirmed: bool = False):
        self.id = id 
        self.space_id = space_id
        self.user_id = user_id
        self.booking_date = booking_date 
        self.is_confirmed = is_confirmed

    
    def __eq__(self, other): 
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Booking({self.space_id}, {self.user_id}, {self.booking_date})"
