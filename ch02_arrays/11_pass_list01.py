# 리스트에서 임의의 원솟값을 업데이트하기
# call by object reference

def change(lst, idx, val):
    lst[idx] = val

x = [11, 22, 33, 44, 55]

print("x = ", x)

index = int(input("업데이트 할 인덱스를 입력하세요.: "))
value = int(input("업데이트 할 값을 입력하세요.: "))

change(x, index, value)
print("x = ", x)
