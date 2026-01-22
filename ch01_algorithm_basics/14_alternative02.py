# +와 -를 번갈아가며 줄바꿈없이 출력, 조건 실행 효율 개선

print("+와 -를 번갈아가며 출력합니다. ")
n = int(input("몇 개를 출력할까요?"))

# for문 반복 n//2번
for i in range(n // 2):
    print("+-", end="")

# 조건 실행 비교 1번
if n % 2:
    print("+")

