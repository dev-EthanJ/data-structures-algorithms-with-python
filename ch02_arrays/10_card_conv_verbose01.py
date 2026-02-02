# 10진수 정숫값을 입력받아 2~16진수로 변환하여 출력하기 

from re import L


def card_conv(x: int, r: int) -> str:
    
    # 변환 후 문자열
    d = ""
    dchar = "0123456789ABCDEF"
    n = len(str(x)) # 변환 전 자릿수

    print(f"{r:2} | {x:{n}d}")
    
    # 몫이 남아있을 때 (0이 아닐 때)
    while x > 0:
        print("   +" + (n + 2) * "-")
        if x // r: # 몫이 있다면
            print(f"{r:2} | {x // r:{n}d} --- {x % r}({dchar[x % r]})")
        else: # 몫 == 0 이면
            print(f"   | {x // r:{n}d} --- {x % r}({dchar[x % r]})")
        
        d += dchar[x % r]
        x //= r

    return d[::-1]

if __name__ == "__main__":
    print("10진수를 n진수로 변환합니다.")

    while True:
        while True:
            number = int(input("변환할 양의 정수를 입력하세요."))
            if number > 0: break

        while True:
            card = int(input("몇 진수로 변환할까요(2 - 16)? "))
            if 2 <= card and card <= 16:
                break
        
        print(f"{card}진수로 표현했을 때, {card_conv(number, card)}입니다.")

        retry = input("이어서 변환할까요? (Y/N)")
        if retry in ["N", "n"]:
            break
