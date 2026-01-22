# 정수 a부터 b까지의 정수의 합 구하기, for문

# 입력 받기
print("정수 a부터 정수 b까지 정수의 합을 구합니다.")
a = int(input("정수 a를 입력하세요. :"))
b = int(input("정수 b를 입력하세요. :"))

# 오름차순 정렬 (a <= b)
if a > b:
    a, b = b, a

sum = 0
for i in range(a, b + 1):
    sum += i

print(f"{a}부터 {b}까지 정수의 합은 {sum}입니다.")