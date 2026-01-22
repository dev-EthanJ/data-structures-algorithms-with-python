# 1부터 n까지 자연수의 합 구하기, n값은 양의 정수만 입력받음

print("1부터 n까지 자연수의 합을 구합니다.")

# 의도된 무한 loop
while True:
    n = int(input("양의 정수(자연수)를 입력하세요.:"))
    if n > 0:
        break

sum = 0
for i in range(1, n + 1):
    sum += i

print(f"1부터 {n}까지 자연수의 총합은 {sum}입니다.")