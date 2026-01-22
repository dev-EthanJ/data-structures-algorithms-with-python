# 반복문 건너뛰기

# 1부터 12까지 8 건너뛰고 출력하기
for i in range(1,13):
    # for문 반복마다 비교조건식과 continue문이 실행됨 > 비효율적
    if i == 8:
        continue
    else:
        print(i, end=" ")
print()

# 비교조건식과 continue문 개선
for i in list(range(1, 8)) + list(range(9, 13)):
    print(i, end=" ")