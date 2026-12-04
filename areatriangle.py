#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Calculates area of a triangle.


# Function definition
def CalcArea(base, height):

    # Calculate and display area
    area = (base * height) / 2
    print("The area of the triangle is {} cm²".format(area))


def main():

    # Get base and height from the user
    base_str = input("Enter the height of the triangle (cm): ")
    height_str = input("Enter the base of the triangle (cm): ")

    # Check if they are valid numbers
    try:
        base_float = float(base_str)
        height_float = float(height_str)

        # Base and height should be greater than zero
        if height_float <= 0 or base_float <= 0:
            print("Your numbers have to be greater than 0.")

            # function call
        else:
            CalcArea(base_float, height_float)
    except ValueError:
        print(
            "Either one or both of your numbers are not valid integers. Please, enter new ones."
        )


if __name__ == "__main__":

    main()
