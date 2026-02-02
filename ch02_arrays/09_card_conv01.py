# 10진수 정숫값을 입력받아 n진수로 변환하여 출력하기

def card_conv(x: int, r: int) -> str:
    # 정수 값 x를 r진수로 변환한 뒤 그 수를 나타내는 문자열을 반환
    d = ""
    dchar = "0123456789ABCDEF"

    while x > 0:
        # 정수값을 r로 나눈 나머지를 결합
        d += dchar[x % r]
        # 남은 몫에 대해 이어서 계산 수행
        x //= r

    return d[::-1]

if __name__ == "__main__":
    print("10진수를 n진수로 변환합니다.")

    while True:
        while True:
            number = int(input("변환할 양의 정수를 입력하세요. "))
            if number > 0: break

        while True:
            cd = int(input("몇 진수로 변환할까요? "))
            if 2 <= cd and cd <= 16: break

        print(f"{cd}진수로는 {card_conv(number, cd)}입니다.")

        retry = input("한 번 더 변환할까요? (Y/N): ")
        if retry in ["N", "n"]:
            break
    
