def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    sample = [5, 3, 7, 1, 9]
    target = 1
    print("Values:", sample)
    print("Target:", target)
    print("Index:", linear_search(sample, target))
