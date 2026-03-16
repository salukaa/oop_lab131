from reader import read_figures

def find_max_area(figures):
    max_area = None
    for fig in figures:
        if max_area is None or fig.area() > max_area.area():
            max_area = fig
    return max_area

def find_max_perimeter(figures):
    max_perimeter = None
    for fig in figures:
        if max_perimeter is None or fig.perimeter() > max_perimeter.perimeter():
            max_perimeter = fig
    return max_perimeter

def main():
    files = [
        "data/input01.txt",
        "data/input02.txt",
        "data/input03.txt",
    ]

    best_area_fig = None
    best_area_file = None

    best_perimeter_fig = None
    best_perimeter_file = None

    for filepath in files:
        figures = read_figures(filepath)

        max_area = find_max_area(figures)
        max_perimeter = find_max_perimeter(figures)

        if best_area_fig is None or max_area.area() > best_area_fig.area():
            best_area_fig = max_area
            best_area_file = filepath

        if best_perimeter_fig is None or max_perimeter.perimeter() > best_perimeter_fig.perimeter():
            best_perimeter_fig = max_perimeter
            best_perimeter_file = filepath

    print("Figure with max area:")
    print(f"  File: {best_area_file}")
    print(f"  Figure: {best_area_fig.name()}, area = {best_area_fig.area()}")

    print()

    print("Figure with max perimeter:")
    print(f"  File: {best_perimeter_file}")
    print(f"  Figure: {best_perimeter_fig.name()}, perimeter = {best_perimeter_fig.perimeter()}")


main()