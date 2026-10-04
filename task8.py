test_tuples = [("tunji", 1), ("tobe", 2), ("lawal", 3), ("peculiar", 4), ("tunji", 5)]
def task8():
    my_sorted_tup = sorted(test_tuples, key=lambda x: x[-1])
    print(my_sorted_tup)
task8()