from lib.booking import Booking 

class BookingRepository():
    def __init__(self, connection): 
        self._connection = connection
    
    def all(self):
        rows = self._connection.execute('SELECT * from bookings')
        bookings = [] 
        for row in rows: 
            booking = Booking(row ['id'], row['space_id'], row['user_id'], row['booking_date'])
            bookings.append(booking)
        return bookings
    
    def find(self, booking_id):
        rows = self._connection.execute('SELECT * FROM bookings WHERE id = %s', [booking_id])
        row = rows[0]
        return Booking(row ['id'], row['space_id'], row['user_id'], row['booking_date'])
    
    def create(self, booking): 
        rows = self._connection.execute('INSERT INTO bookings (space_id, user_id, booking_date) VALUES (%s, %s, %s) RETURNING ID', [booking.space_id, booking.user_id, booking.booking_date])
        booking.id = rows[0]['id']
        return None

    def delete(self, booking_id):
        self._connection.execute('DELETE FROM bookings WHERE id = %s', [booking_id])