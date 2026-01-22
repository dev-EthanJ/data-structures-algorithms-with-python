# +와 -를 번갈아 출력하기, 줄바꿈 없이 출력

print("+와 -를 번갈아 출력합니다.")
n = int(input("몇 개를 출력할까요? "))

for i in range(n):
    # for문 i값이 바뀔때마다 조건문 실행, 비효율적
    if i % 2 == 0:
        print("+", end="")
    else:
        print("-", end="")

