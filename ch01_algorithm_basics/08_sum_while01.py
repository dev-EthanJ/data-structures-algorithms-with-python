# 1부터 n까지 자연수의 합 while문으로 구하기

print("1부터 n까지 자연수의 합을 구합니다.")
n = int(input("자연수 n값을 입력하세요: "))

sum = 0
i = 1

while i <= n:
    sum += i
    i += 1


print(f"1부터 {n}까지 자연수의 합은 {sum}입니다. ")
print(f"i값은 {i}입니다.")