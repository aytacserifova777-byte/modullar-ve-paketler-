import math 
def circle_area(r):
    return math.pi*r**2
def rectangle_area(a,b):
    return a*b
def triangle_area(a,h):
    return (a*h)/2
if __name__=="__main__":
    print("dairenin sahesi:", circle_area(5))
    print("duzbucaqlinin sahesi:", rectangle_area(4, 6))
    print("ucbucagin  sahesi:", triangle_area(4, 6))


