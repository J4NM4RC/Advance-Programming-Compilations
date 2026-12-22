print("Print a Rectangle")
print("Enter the Length and Width of the Rectangle. Note: '*' = 1cm")

def display(r_width, r_length):
    print("")
    # Top edge
    print("* " * r_width)

    # Middle part
    for _ in range(r_length - 2):
        print("*" + "  " * (r_width - 2) + " *")

    # Bottom edge
    if r_length > 1:
        print("* " * r_width)

def calculate(w, l):
    area = l * w
    perimeter = 2 * (l + w)
    print(f"\nRectangle's Area: {area} cm^2")
    print(f"Rectangle's Perimeter: {perimeter} cm")

while True:
    try:
        width = int(input("\nWidth: "))
        length = int(input("Length: "))

        if width <= 0 or length <= 0:
            print("\n❌ Value cannot be zero or negative.")
            continue

        display(width, length)
        calculate(width, length)
        break

    except ValueError:
        print("❌ Please input a valid number!")
