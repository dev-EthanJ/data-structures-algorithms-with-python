# 리스트의 원소와 복사
# 리스트 얕은 복사 (shallow copy) .copy() 함수
x = [[1, 2, 3], [4, 5, 6]]
y = x.copy()

x[0][1] = 9
print(x)
print(y)

# 리스트 깊은 복사 (deep copy) copy.deepcopy() 함수
import copy

a = [[1, 2, 3], [4, 5, 6]]
b = copy.deepcopy(a)

a[0][1] = 10
print(a)
print(b)