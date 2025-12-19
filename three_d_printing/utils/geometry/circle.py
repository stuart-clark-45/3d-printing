from three_d_printing.utils.geometry.point import Point


class Circle:
    def __init__(self, center: Point, radius: float):
        self.center = center
        self.radius = radius
    
    def __repr__(self):
        return f"Circle(center={self.center}, radius={self.radius})"