#Function calling flow: Order total may call a function that calculates sales tax. Based on the type of product, apply GST and calculate the total.
# Display the number of products purchased and the total product purchase, sorting by applied GST.
def calculate_gst(amount, gst):
    tax = amount * gst / 100
    return tax

def order_total():
    n = int(input("Enter number of products: "))

    total = 0

    for i in range(n):
        print("\nProduct", i + 1)
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        gst = float(input("Enter GST rate: "))

        tax = calculate_gst(price, gst)
        final = price + tax

        print("Product:", name)
        print("GST:", tax)
        print("Total:", final)

        total = total + final

    print("\nNumber of products:", n)
    print("Total order amount:", total)

order_total()
