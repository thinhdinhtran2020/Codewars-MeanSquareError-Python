def solution(array_a, array_b):
    avg_arr = []
    for num1, num2 in zip(array_a, array_b):
        avg_arr.append(abs(num1 - num2) ** 2)
    return sum(avg_arr) / len(avg_arr)
