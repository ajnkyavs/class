import numpy as np


# 1
arr = np.array([1, 2, 3, 4, 5])
print("1.", arr)



# 2
arr = np.array([10, 20, 30, 40])
print("2.", arr[2])


# 3
arr = np.arange(1, 11)
print("3.", arr)



# 4
arr = np.zeros(5)
print("4.", arr)


# 5
arr = np.ones((3, 3))
print("5.\n", arr)



# 6
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("6.", arr.shape)


# 7
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("7.", arr.ndim)



# 8
arr = np.array([10, 20, 30, 40, 50])
print("8.", arr[1:4])


# 9
arr = np.array([1, 2, 3, 4, 5])
print("9.", arr * 10)



# 10
arr = np.array([12, 5, 8, 20, 15])
print("10. Sum:", np.sum(arr))
print("    Mean:", np.mean(arr))
print("    Maximum:", np.max(arr))
print("    Minimum:", np.min(arr))


# 11
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("11.", arr[arr % 2 == 0])



# 12
arr = np.array([5, 2, 8, 1, 9, 3])
print("12.", np.sort(arr))


# 13
arr = np.array([10, 60, 30, 80, 45, 90])
print("13.", np.where(arr > 50))



# 14
arr = np.array([1, 2, 3, 4, 5, 6])
print("14.\n", arr.reshape(2, 3))


# 15
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print("15. Addition:", arr1 + arr2)
print("    Subtraction:", arr1 - arr2)
print("    Multiplication:", arr1 * arr2)
print("    Division:", arr1 / arr2)



# 16
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])
print("16.\n", np.dot(arr1, arr2))


# 17
arr = np.array([[1, 2, 3], [4, 5, 6]])
print("17.\n", arr.T)



# 18
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 100
print("18.", arr)


# 19
arr = np.arange(1, 26).reshape(5, 5)
print("19. Array:\n", arr)
print("    Second row:", arr[1, :])
print("    Third column:", arr[:, 2])



# 20
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])
print("20. Row sums:", np.sum(arr, axis=1))
print("    Column sums:", np.sum(arr, axis=0))
print("    Overall mean:", np.mean(arr))
print("    Elements greater than 45:", arr[arr > 45])


# 21
arr = np.arange(2, 21, 2)
print("21.", arr)



# 22
arr = np.linspace(0, 1, 10)
print("22.", arr)


# 23
arr = np.array([3, 7, 2, 9, 4, 8])
print("23.", np.argmax(arr))



# 24
arr = np.array([10, 20, 30, 40, 50])
print("24.", arr[::-1])


# 25
arr = np.array([1, 2, 2, 3, 4, 4, 5])
print("25.", np.unique(arr))



# 26
arr = np.array([10, 30, 15, 40, 25, 50])
print("26.", np.sum(arr > 25))


# 27
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print("27.\n", arr.reshape(3, 3))



# 28
arr = np.array([[1, 2], [3, 4], [5, 6]])
print("28.", arr.flatten())


# 29
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
print("29.", np.concatenate((arr1, arr2)))



# 30
arr = np.array([1, 2, 3, 4, 5, 6])
parts = np.split(arr, 3)
print("30.", parts)


# 31
arr = np.array([10, 20, 30, 40, 50])
print("31.", np.std(arr))



# 32
arr = np.array([2, 4, 6, 8, 10])
print("32.", np.var(arr))


# 33
arr = np.array([1, 2, 3, 4, 5])
print("33.", np.cumsum(arr))



# 34
arr = np.array([1, 2, 3, 4, 5])
print("34.", np.cumprod(arr))


# 35
arr = np.array([1, 2, 3, 4, 5, 6, 7])
arr[arr % 2 != 0] = -1
print("35.", arr)



# 36
arr = np.array([[1, 5, 3],
                [8, 2, 6],
                [4, 9, 7]])
print("36.", np.max(arr, axis=1))


# 37
arr = np.array([[5, 2, 8],
                [1, 7, 3],
                [6, 4, 9]])
print("37.", np.min(arr, axis=0))



# 38
arr = np.eye(4)
print("38.\n", arr)


# 39
arr = np.random.randint(1, 21, (3, 3))
print("39.\n", arr)



# 40
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([3, 4, 5, 6, 7])
print("40.", np.intersect1d(arr1, arr2))



# 41
names = np.array(["Amit", "Riya", "Rahul", "Neha", "Priya"])

student_data = np.array([
    [18, 92, 85],
    [19, 78, 90],
    [17, 88, 72],
    [20, 95, 80],
    [18, 65, 68]
])
print("41. Shape:", student_data.shape)


# 42
ages = student_data[:, 0]
print("42. Average age:", np.mean(ages))



# 43
math_marks = student_data[:, 1]
print("43. Math marks:", math_marks)


# 44
science_marks = student_data[:, 2]
print("44. Highest Science mark:", np.max(science_marks))



# 45
result = student_data[:, 1] > 90
print("45. Student names:", names[result])
print("    Student details:\n", student_data[result])


# 46
student_data[:, 1] = student_data[:, 1] + 5
print("46. Updated student data:\n", student_data)



# 47
ages = student_data[:, 0]
print("47. Number of students:", np.sum(ages < 19))


# 48
print("48. Average Math and Science marks:",
      np.mean(student_data[:, 1:3], axis=0))



# 49
result = (student_data[:, 1] >= 80) & (student_data[:, 2] >= 80)
print("49. Student names:", names[result])
print("    Student details:\n", student_data[result])


# 50
student_data[student_data[:, 2] < 75, 2] = 0
print("50. Updated student data:\n", student_data)





