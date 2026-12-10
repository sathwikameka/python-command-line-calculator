def add( a, b ):
    return a + b
def sub( a, b ):
    return a - b
def mul( a, b ):
    return a * b
def div( a, b ):
    if b == 0:
        print ("error division by zero not allowed")
    return a / b
a = float (input ("enter a = "))
b = float (input ("enter b = "))
while True:
 print (" 1.addition \n 2.subtraction \n 3.multiplication \n 4.division \n 5.exit")
 c = 0
 c =int (input("enter your choice = "))
 if c ==5:
        break

 while c != 5:
     match c:
        case 1:
            print ("addition is " , add(a, b))
            break
        case 2:
            print ("subtraction is ", sub(a, b))
            break
        case 3:
            print ("multiplication is ", mul(a, b))
            break
        case 4:
            print ("division is ", div(a, b))
            break
        case 5:
            print ("exit")

    