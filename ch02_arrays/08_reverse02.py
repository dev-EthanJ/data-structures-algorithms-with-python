# 리스트를 역순으로 정렬하는 reverse() 함수

my_list = [ 11, 22, 33, 44, 55]

my_list.reverse()

# 원본에 반영됨
print(my_list)

# 역순으로 정렬한 리스트 생성 -> reversed() 함수로 iterable 객체 생성
rev_list = list(reversed(my_list))
print(rev_list)