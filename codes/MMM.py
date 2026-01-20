import statistics
def mean_median_mode(list1):
    """A function to find the mean, median and mode of a list"""
    return statistics.mean(list1), statistics.median(list1), statistics.mode(list1)
    
    
a = mean_median_mode([3,9,6,92,6,61,3,8,24,82,23,66])
e,f,g = mean_median_mode([3,9,6,92,6,61,3,8,24,82,23,66])
print(f"{a}\n")
print(f"{e} is the mean,\n{f} is the median, \n{g} is the mode"  )
