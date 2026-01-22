# 10 ~ 99 사이의 난수 n개 생성, 13이 나오면 중단
import random

n = int(input("난수의 개수를 입력하세요.: "))

for i in range(n):
    r = random.randint(10, 99)
    print(r, end=" ")
    if r == 13: 
        print(f", break.")
        break
# for문에 뒤따르는 else문
else:
    print("모든 난수가 생성되었습니다.")