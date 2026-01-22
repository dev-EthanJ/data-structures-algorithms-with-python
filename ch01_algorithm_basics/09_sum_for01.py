# 1부터 n까지 자연수의 합 for문으로 구하기

print("1부터 n까지 자연수의 합을 구합니다.")
n = int(input("자연수 n값을 입력하세요.: "))

sum = 0
for i in range(1, n + 1):
    sum += i

print(f"1부터 {n}까지 자연수의 합은 {sum}입니다.")

# 가우스의 덧셈
result = n * (n + 1) // 2

print(f"가우스의 덧셈 공식으로 구한 자연수의 합은 {result}입니다.")