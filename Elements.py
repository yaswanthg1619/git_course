def count_frequency(lst):
    freq = {}
    for item in lst:
        if item in freq:
            freq[item] += 1  
        else:
            freq[item] = 1   
    return freq

items = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
freq = count_frequency(items)
print(freq)
