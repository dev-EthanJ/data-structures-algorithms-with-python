# 1000 이하의 소수를 나열하기, 알고리즘 개선 1

counter = 0
ptr = 0 # 이미 찾은 소수의 갯수
prime = list() # 소수를 저장하는 배열

prime.append(2)
ptr += 1

flag = False
for n in range (3, 1001, 2): # 홀수만 대상으로 설정
    flag = True
    for i in range(1, ptr):
        counter += 1
        if n % prime[i] == 0: # 나누어 떨어지면(소수가 아니면)
            flag = False
            break
    if flag:
        prime.append(n)
        ptr += 1

for i in range(ptr):
    print(prime[i])

print(f"나눗셈을 실행한 횟수: {counter}")