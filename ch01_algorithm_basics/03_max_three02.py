# 세 정수의 최댓값 구하기
def get_max(a, b, c):
    max = a
    if b > max: max = b
    if c > max: max = c

    return max

def print_max(a, b, c):
    print(f"get_max({a}, {b}, {c}) == {get_max(a, b, c)}")


print_max(3, 2, 1)
print_max(3, 2, 2)
print_max(3, 1, 2)
print_max(1, 2, 3)
print_max(2, 3, 1)