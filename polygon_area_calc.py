class Rectangle:
    def __init__(self,width,height):
        self.height = height
        self.width = width

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def set_width(self,w):
        self.width = w
    def set_height(self,h):
        self.height = h

    def get_area(self):
        return self.height*self.width

    def get_perimeter(self):
        return 2*(self.height+self.width)

    def get_diagonal(self):
        return ((self.width)**2+(self.height)**2)**0.5
    def get_picture(self):
        if self.height>50 or self.width>50:
            return "Too big for picture."
        string = ""
        for i in range(self.height):
            string+='*'*self.width+"\n"
        return string
    
    def get_amount_inside(self,shape):
        return (self.width//shape.width)*(self.height//shape.height)

class Square(Rectangle):
    def __init__(self,side):
        self.height = side
        self.width = side

    def __str__(self):
        return f"Square(side={self.width})"
    
    def set_side(self,side):
        self.height = side
        self.width = side
    def set_width(self,side):
        self.height = side
        self.width = side
    def set_height(self,side):
        self.height = side
        self.width = side

