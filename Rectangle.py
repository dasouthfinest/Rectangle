# O'Tria Fee
# CIS261
# Rectangle

class Rectangle:
    # Create constructor (__init__) to initialize height and width
    def __init__(self, height, width):
        self.height = height
        self.width = width

    # Create method to calculate perimeter
    def calculate_perimeter(self):
        return 2 * (self.height + self.width)

    # Create method to calculate area
    def calculate_area(self):
        return self.height * self.width

    # Create method to print rectangle details
    def print_rectangle(self):
        # Build the top and bottom rows with spaces between stars
        top_bottom = " ".join(["*"] * self.width)

        # Print top row
        print(top_bottom)

        # Middle rows (hollow)
        for _ in range(self.height - 2):
            print("*" + " " * (2 * self.width - 3) + "*")

        # Print bottom row (only if height > 1)
        if self.height > 1:
            print(top_bottom)


# Test your Rectangle class here
def main():
    # Create rectangle object(s)
    print("Rectangle Calculator")
    print()  

    while True:
        height = int(input("Height: "))
        width = int(input("Width: "))

        rect = Rectangle(height, width)

        # Test all methods
        print("Perimeter:", rect.calculate_perimeter())
        print("Area:", rect.calculate_area())
        print()  # blank line after Area

        rect.print_rectangle()

        choice = input("\nContinue? (y/n): ")
        print()
        if choice.lower() != "y":
            break


if __name__ == "__main__":
    main()




