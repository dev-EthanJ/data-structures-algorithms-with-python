# 배열 원소의 최댓값 구하기
from typing import Any, Sequence

def max_of(a: Sequence) -> Any:
    maximum = a[0]
    for i in range(1, len(a)):
        if maximum < a[i]:
            maximum = a[i]

    return maximum

if __name__ == "__main__":
    print("배열의 최댓값을 구합니다.")

    num = int(input("배열의 원소 갯수를 입력하세요. : "))
    my_array = [0 for i in range(num)]

    for i in range(num):
        my_array[i] = int(input(f"x[{i}] 값을 입력하세요. : "))
    
    print(f"최댓값은 {max_of(my_array)}입니다. ")