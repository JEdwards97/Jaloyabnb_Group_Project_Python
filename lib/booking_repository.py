from lib.booking import Booking 

class BookingRepository():
    def __init__(self, connection): 
        self._connection = connection
    
    def all(self):
        rows = self._connection.execute('SELECT * from bookings')
        bookings = [] 
        for row in rows: 
            booking = Booking(row ['id'], row['space_id'], row['user_id'], row['booking_date'], row['is_confirmed'])
            bookings.append(booking)
        return bookings
    
    def all_user(self, user_id):
        rows = self._connection.execute('SELECT * from bookings WHERE user_id = %s',[user_id])
        bookings = [] 
        for row in rows: 
            booking = Booking(row['id'], row['space_id'], row['user_id'], row['booking_date'], row['is_confirmed'])
            bookings.append(booking)
        return bookings
    
    def all_space(self, space_id):
        rows = self._connection.execute('SELECT * from bookings WHERE space_id = %s',[space_id])
        bookings = [] 
        for row in rows: 
            booking = Booking(row['id'], row['space_id'], row['user_id'], row['booking_date'], row['is_confirmed'])
            bookings.append(booking)
        return bookings
    
    def find(self, booking_id):
        rows = self._connection.execute('SELECT * FROM bookings WHERE id = %s', [booking_id])
        row = rows[0]
        return Booking(row ['id'], row['space_id'], row['user_id'], row['booking_date'], row['is_confirmed'])
    
    def create(self, booking): 
        rows = self._connection.execute('INSERT INTO bookings (space_id, user_id, booking_date, is_confirmed) VALUES (%s, %s, %s, %s) RETURNING ID', [booking.space_id, booking.user_id, booking.booking_date, booking.is_confirmed])
        booking.id = rows[0]['id']
        return None

    def delete(self, booking_id):
        self._connection.execute('DELETE FROM bookings WHERE id = %s', [booking_id])

    def update(self, booking):
        self._connection.execute('UPDATE bookings SET space_id = %s, user_id = %s, booking_date = %s, is_confirmed = %s WHERE id = %s', [booking.space_id, booking.user_id, booking.booking_date, booking.is_confirmed, booking.id])
        return None 
    
    def confirm(self, booking): 
        self._connection.execute('UPDATE bookings SET is_confirmed = True WHERE id = %s', [booking.id])
        return