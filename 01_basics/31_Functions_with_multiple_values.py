import statistics

def mean_med_mod(list1):
    return [statistics.mean(list1),statistics.median(list1),statistics.mode(list1)]

print(mean_med_mod([3,45,56,3,2,1,89]))