# *를 n개 출력, m개마다 줄바꿈, if문 조건식 반복 실행 개선

print("*를 줄바꿈하며 출력합니다.")
n = int(input("*를 몇 개 출력할까요?: "))
m = int(input("몇 개의 *마다 줄바꿈 할까요?: "))

# for문 반복횟수 감소, if문 비교 실행하지 않음
for i in range(n // m):
    print("*" * m)

# 나머지가 있다면 출력
if n % m:
    print("*" * (n % m))