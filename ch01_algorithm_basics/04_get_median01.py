# 세 정수를 입력받아 중앙값(median) 구하기

def get_med(a, b, c):
    if a >= b:
        if b >= c:
            return b
        elif c >= a:
            return a
        else:
            return c
    elif a > c: # a < b
        return a
    elif b > c: # a < b and a <= c
        return c
    else: # a < b and a <= c and b <= c
        return b

# get_med() 함수에 비해 비효율적
def new_get_med(a, b, c):
    if (b >= a and a >= c) or (c >= a and a >= b):
        return a
    # 이미 비교를 마친 a, b를 다시 비교해서 판단
    elif (a >= b and b >= c) or (c >= b and b >= a):
        return b
    else:
        return c


while(True):
    print("세 정수의 중앙값을 구합니다. 종료하려면 0, 0, 0을 입력하세요.")

    a = int(input("정수 a를 입력하세요.: "))
    b = int(input("정수 b를 입력하세요.: "))
    c = int(input("정수 c를 입력하세요.: "))

    if a == b == c == 0: break
    # print(f"세 정수의 중앙값은 {get_med(a, b, c)}입니다. ")
    print(f"세 정수의 중앙값은 {new_get_med(a, b, c)}입니다. ")