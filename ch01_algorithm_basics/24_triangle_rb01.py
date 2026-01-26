# 오른쪽 아래가 직각인 이등변 삼각형 *로 출력하기

side = int(input("오른쪽 아래가 직각인 이등변 삼각형을 출력합니다.\n짧은 변의 길이를 입력하세요: "))

for i in range(side):
    for j in range(side - i - 1, 0, -1):
        print(" ", end=" ")
    for k in range(i + 1):
        print("*", end=" ")
    print("")