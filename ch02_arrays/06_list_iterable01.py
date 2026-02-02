# 리스트의 모든 원소를 스캔하기(원소 수를 미리 파악)

x = [ "John", "George", "Paul", "Ringo" ]

for i in range(len(x)):
    print(f"x[{i}] = {x[i]}")

# 리스트의 모든 원소를 enumerate() 함수로 스캔하기

for i, name in enumerate(x):
    print(f"x[{i}] = {name}")

# 리스트의 모든 elements를 enumerate() 함수로 스캔해서 1부터 카운트

for i, name in enumerate(x, 1):
    print(f"x[{i}] = {name}")

# 리스트의 모든 원소를 스캔하기 (인덱스값 사용 안함)

for i in x:
    print(i)
