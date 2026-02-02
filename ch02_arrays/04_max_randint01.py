# 배열 원소의 최댓값 구하기, randint로 원솟값 생성

import random
from array_max import max_of

print("난수의 최댓값을 구합니다.")
num = int(input("난수의 갯수를 입력하세요. : "))
low = int(input("난수의 최솟값을 입력하세요. : "))
high = int(input("난수의 최댓값을 입력하세요. : "))

data_array = [0] * num

for i in range(num):
    data_array[i] = random.randint(low, high)

print(data_array)
print("이 중에 최댓값은 %d입니다." %max_of(data_array))