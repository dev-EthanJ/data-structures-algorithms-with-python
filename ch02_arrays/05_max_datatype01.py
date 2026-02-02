# 각 원소의 최댓값을 구해서 출력하기
from array_max import max_of

t = (4, 7, 5.6, 2, 3.14, 1)
s = "string"
sl = ["DTS", "AAC", "DAAA"]
nl = [[1, 2, 3], [1, 2, 3, 4], [4, 4, 4]]
print(f"{t}의 최댓값은 {max_of(t)}입니다.")
print(f"{s}의 최댓값은 {max_of(s)}입니다.")
print(f"{sl}의 최댓값은 {max_of(sl)}입니다.")
print(f"{nl}의 최댓값은 {max_of(nl)}입니다.")