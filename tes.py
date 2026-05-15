def selection_sort_ascending(data):
    n = len(data)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if data[j] < data[min_index]:
                min_index = j

        data[i], data[min_index] = data[min_index], data[i]
    return data


def selection_sort_descending(data):
    n = len(data)
    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if data[j] > data[max_index]:
                max_index = j

        data[i], data[max_index] = data[max_index], data[i]
    return data


data1 = [54, 12, 32, 80, 10, 14, -21, -85, -14, 91]
data2 = [-6, -5, 9, 85, -60, -17, 78, 80, 70, 24]

print("Data 1 Ascending:")
print(selection_sort_ascending(data1))

print("Data 2 Descending:")
print(selection_sort_descending(data2))