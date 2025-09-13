#Accept the length and the breadth of a rectangle from the user
#and calculate its area and perimeter
length=float(input("Enter length"))
breadth=float(input("Enter breadth"))
area=length*breadth
perimeter=2*(length+breadth)
print("Area= "+str(area))
print("Perimeter= "+str(perimeter))