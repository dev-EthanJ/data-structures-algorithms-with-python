# *를 n개 출력, m개 마다 줄바꿈하기

# n, m 입력받기
print("*를 줄바꿈하며 출력합니다.")
n = int(input("총 *를 몇 개 출력할까요? : "))
m = int(input("몇 개의 *마다 줄바꿈을 할까요? : "))

for i in range(1, n + 1):
    # for문 반복할 때마다 if문 조건식 실행, 비효율적 
    if i % m == 0:
        print("*")
    else:
        print("*", end="")

