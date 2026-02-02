# 뮤터블 시퀀스 원소를 역순으로 정렬

from typing import Any, MutableSequence

def reverse_array(array: MutableSequence) -> None:
    n = len(array)
    for i in range(n // 2):
        array[i], array[n - 1 - i] = array[n - 1 - i], array[i]

if __name__ == "__main__":
    print("배열 원소를 역순으로 정렬합니다. ")
    number = int(input("원소 갯수를 입력하세요.: "))
    my_array = [0] * number

    for i in range(number):
        my_array[i] = int(input(f"array[{i}]값을 입력하세요. "))

    reverse_array(my_array)

    print("배열 원소를 역순으로 정렬했습니다.")

    for i in range(number):
        print(f"array[{i}] = {my_array[i]}")
