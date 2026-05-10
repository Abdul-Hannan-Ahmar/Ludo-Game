
class Location:
    def __init__(self, index, coordinates, origin, concerned_list):
        self.i = index
        self.x_coor = coordinates[0]
        self.y_coor = coordinates[1]
        self.origin = origin
        self.list = concerned_list

    def getIndex(self):
        return self.i

    def getX_value(self):
        return self.x_coor

    def getY_value(self):
        return self.y_coor

    def getOrigin(self):
        return self.origin

    def setX_value(self, new):
        newX_coor = new
        self.x_coor = newX_coor

    def setY_value(self, new):
        newY_coor = new
        self.y_coor = newY_coor

    def setIndex(self, new):
        newIndex = new
        self.i = newIndex

    def notOrigin(self):
        self.origin = False

    def movement(self, roll):
        # global self.li
        self.i = self.i + roll
        self.x_coor = self.list[self.i][0]
        self.y_coor = self.list[self.i][1]
