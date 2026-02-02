# 리스트: 원소를 변경할 수 있는 mutable 객체

list01 = []
list02 = [1, 2, 3]
list03 = ['A', 'B', 'C', ] # 맨 마지막 item에 쉼표 써도 됨

# list() 함수: 다양한 자료형 객체를 list화
list04 = list() # 빈 리스트
list05 = list("ABC")
list06 = list([1, 2, 3])
list07 = list((1, 2, 3))
list08 = list({1, 2 ,3}) # set의 원소를 list화

# 특정 범위의 정수 리스트: range() 함수 활용
list09 = list(range(7))
print(list09)
list10 = list(range(3, 8))
print(list10)
list11 = list(range(3, 13, 2))
print(list11)

list12 = [None for i in range(5)]
print(list12)

# 튜플: 원소 + 순서 결합, 원소를 변경할 수 없는 immutable 객체
tuple01 = () # 빈 튜플
tuple02 = (1, ) # 원소 한 개 튜플 , 필수
tuple03 = 1, # () 생략 가능
tuple04 = 1, 2, 3,
tuple05 = 1, 2, 3
print(tuple04 == tuple05)
tuple08 = 'A', 'B', 'C'

# tuple() 함수: 자료형 객체를 원소로 하는 튜플 생성
tuple06 = tuple()
tuple07 = tuple("ABC")
tuple08 = tuple([1, 2, 3])
tuple09 = tuple({1:"A", 2:"B"})
print(tuple09)

# 특정 범위의 정수값을 원소로 갖는 튜플: range() 함수 활용
tuple10 = tuple(range(9))
print(tuple10)
tuple11 = tuple(range(3, 7))
print(tuple11)
tuple12 = tuple(range(7, 3, -1))
print(tuple12)

# 언팩 unpack
my_list = [1, 2, 3]
x, y, z = my_list
print(x, y, z)

my_tuple = (3, 4, 5)
a, b, c = my_tuple
print(a, b, c)

# slicing으로 원소 꺼내기
s = [11, 22, 33, 44, 55, 66, 77, 88, 99]
# s[i:j] s[i]부터 s[j-1]까지 나열
print(s[2:6])
# s[i:j:k] s[i]부터 s[j-1]까지 k씩 건너뛰며 나열
print(s[::2])