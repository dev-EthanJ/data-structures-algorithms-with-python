# a부터 b까지 정수의 합 구하기, 과정 표현

# 입력값 받기
print("a부터 b까지 정수의 합을 구합니다.")
a = int(input("정수 a를 입력하세요.: "))
b = int(input("정수 b를 입력하세요.: "))

# 오름차순 정렬
if a > b: a, b = b, a

sum = 0
for i in range(a, b + 1):
    # 단 한번의 i == b 조건을 위해 계속 비교 실행은 비효율적임
    if i < b:
        print(f"{i} + ", end="")
    else: # i = b
        print(f"{i} = ", end="")
    sum += i
print(sum)