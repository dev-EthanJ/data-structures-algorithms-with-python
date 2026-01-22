# 가로, 세로의 길이가 양의 정수이고 넓이가 정해진 직사각형에서 변의 길이 경우의 수 나열하기

print("직사각형의 넓이에 대해 가능한 변의 길이 경우의 수를 나열합니다.")
area = int(input("직사각형의 넓이를 입력하세요.: "))

max_length = int(area ** (1 / 2))

for i in range(1, max_length + 1):
    if area % i == 0:
        print(f"{i} * {area // i} = {area}")
