import sys
 #menu of machine 
princes={
    "a": {"F":100,"H":60},
    "b": {"F":150,"H":80},
    "c": {"F":90,"H":50},       
    "d": {"F":120,"H":70},
    "e": {"F":100,"H":60},
    "f": {"F":200,"H":110},
    "g": {"F":200,"H":110},
    "h": {"F":180,"H":100},
    "i": {"F":250,"H":130}


}

print("\t\t*Welcome in our coffee machine coffee*\n")
print("Dark Coffee\t\t\tHot Coffee\t\tCold Coffee")
print("a.Americaino(100/60)\t\td.Latte(120/70)\t\tg.Iced(200/110)\nb.French press(150/80)\t\te.Mocha(100/60)\t\th.Affogato(180/100)\nc.Cold Brew(90/50)\t\tf.Turkish(200/110)\ti.Milk(250/130)")
   #total bill of customer
def order():
    global order_total
    order_total =0

    item_1=input("Enter the alphabate (a-i) to order the coffee=").lower()
    if item_1 in princes:
        ask=input("Enter coffee half or FULL(H-F):").capitalize()
        if ask == "H":
            print("You need half glass coffee!")
            order_total += princes[item_1][ask]
            print("Your coffee has been added to your order!!")
        elif ask == "F":
            print("You need full glass coffee!")
            order_total += princes[item_1][ask]
            print("Your coffee has been added to your order!!")
        else:
            print("You enter wrong! alphabate enter right alphbate!!")
        
    else:
        print("Enter correct alphabate to order coffee")
        


def another_order():

    another_order= input("Do you want something else (y):")
    if another_order  =="y":
        item_2 = input("Enter your second order alphabte(a-i):").lower()
        if item_2 in princes:
            ask=input("Enter coffee half or FULL(H-F):").capitalize()
            if ask == "H":
                print("You need half glass coffee!")
                order_total += princes[item_2][ask]
                print("Your coffee has been added to your order!!")
            elif ask == "F":
                print("You need full glass coffee!")
                order_total += princes[item_2][ask]
                print("Your coffee has been added to your order!!")
        else:
            print("Your enter wrong alphabate!!!")

def main():
    order()
    another_order()
   


    print(f"The total bill of coffees is {order_total}")
    print("Pay bill on this UPI:9588457671@ptyes")
    print("Thank you for visiting our coffee machine!!")




    sys.exit(0)

#call main function
main()