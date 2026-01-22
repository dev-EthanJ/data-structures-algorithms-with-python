# a부터 b까지 정수의 합 구하기, 비교 조건 효율 개선

# 입력 받기
print("a부터 b까지 정수의 합을 구합니다.")
a = int(input("정수 a를 입력하세요.: "))
b = int(input("정수 b를 입력하세요.: "))

# 오름차순 정렬
if a > b:
    a, b = b, a

# 합 구하기, 값 비교 조건 없이
sum = 0
for i in range(a, b):
    print(f"{i} + ", end="")
    sum += i

sum += b
print(f"{b} = {sum}")