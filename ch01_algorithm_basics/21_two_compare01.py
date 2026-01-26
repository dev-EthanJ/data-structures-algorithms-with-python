# 비교 연산자를 연속으로 사용하는 방법과 드모르간의 법칙
# 2자리 양수(10~99) 입력받기

print("2자리 양수를 입력하세요. (10 - 99)")

while True:
    num = int(input("값을 입력하세요.: "))
    if num >= 10 and num <= 99:
        break

print(f"입력받은 양수는 {num}입니다.")


# 비교 연산자를 연속으로 사용하기

print("2자리 양수를 입력하세요. (10 - 99)")

while True:
    num = int(input("값을 입력하세요.: "))
    # C언어와 다르게 chained comparison으로 처리되어 정상 비교 가능
    if 10 <= num <= 99:
        break

print(f"입력받은 양수는 {num}입니다.")

# 드모르간의 법칙 사용하기

print("2자리 양수를 입력하세요. (10 - 99)")

while True:
    num = int(input("값을 입력하세요.: "))
    if not(num < 10 or num > 99):
        break

print(f"입력받은 양수는 {num}입니다.")