from figures.triangle import Triangle
from figures.rectangle import Rectangle
from figures.circle import Circle
from figures.parallelogram import Parallelogram
from figures.trapeze import Trapeze

def read_figures(filename):
    figures = []

    with open(filename, "r") as file:
        for line in file:
            rows = line.split()
            if not rows:
                continue

            fig = rows[0]
            nums = []
            for x in rows[1:]:
                try:
                    nums.append(float(x))
                except:
                    nums.append(0)

            if fig == "Triangle" and len(nums) == 3:
                figures.append(Triangle(nums[0], nums[1], nums[2]))

            elif fig == "Rectangle" and len(nums) == 2:
                figures.append(Rectangle(nums[0], nums[1]))

            elif fig == "Circle" and len(nums) == 1:
                figures.append(Circle(nums[0]))

            elif fig == "Parallelogram" and len(nums) == 3:
                figures.append(Parallelogram(nums[0], nums[1], nums[2]))

            elif fig == "Trapeze" and len(nums) == 4:
                figures.append(Trapeze(nums[0], nums[1], nums[2], nums[3]))

    return figures