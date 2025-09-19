from lib.space import Space 

class SpaceRepository():
    def __init__(self, connection): 
        self._connection = connection
    
    def all(self):
        rows = self._connection.execute('SELECT * from spaces')
        spaces = [] 
        for row in rows: 
            space = Space(row ['id'], row['name'], row['description'], row['price'], row['available_from'], row['available_until'], row['location'], row['user_id'])
            spaces.append(space)
        return spaces
    
    def all_user(self, user_id):
        rows = self._connection.execute('SELECT * from spaces WHERE user_id = %s',[user_id])
        spaces = [] 
        for row in rows: 
            space = Space(row['id'], row['name'], row['description'], row['price'], row['available_from'], row['available_until'], row['location'], row['user_id'])
            spaces.append(space)
        return spaces
    
    def find(self, space_id):
        rows = self._connection.execute('SELECT * FROM spaces WHERE id = %s', [space_id])
        row = rows[0]
        return Space(row ['id'], row['name'], row['description'], row['price'], row['available_from'], row['available_until'], row['location'], row['user_id'])
    
    def create(self, space): 
        rows = self._connection.execute('INSERT INTO spaces (name, description, price, available_from, available_until, location, user_id) VALUES (%s, %s, %s, %s, %s, %s, %s) RETURNING ID', [space.name, space.description, space.price_per_night, space.available_from, space.available_until, space.location, space.user_id])
        space.id = rows[0]['id']
        return None

    def delete(self, space_id):
        self._connection.execute('DELETE FROM spaces WHERE id = %s', [space_id])

    def update(self, space):
        self._connection.execute('UPDATE spaces SET name = %s, description = %s, price = %s, available_from = %s, available_until = %s, location = %s, user_id = %s WHERE id = %s', [space.name, space.description, space.price_per_night, space.available_from, space.available_until, space.location, space.user_id, space.id])
        return None
    
    def find_by_location(self, location):
        query = "SELECT * FROM spaces WHERE location ILIKE %s"
        param = [f"%{location}%"]
        rows = self._connection.execute(query, param)
        spaces = []
        for row in rows: 
            spaces.append(Space(row ['id'], row['name'], row['description'], row['price'], row['available_from'], row['available_until'], row['location'], row['user_id']))
        return spaces    