# 1,000 이하의 소수를 나열하기, 알고리즘 개선 ver

counter = 0
ptr = 0
prime = list()

prime.append(2)
prime.append(3)
ptr += 2

for n in range(5, 1001, 2): # 홀수만 대상으로 설정
    i = 1 # prime[] 3부터 시작
    flag = True

    while prime[i] * prime[i] <= n: # n의 제곱근 이하일 때
        counter += 2 # 곱셈, 나눗셈 수행
        if n % prime[i] == 0: # 나누어 떨어질 때 (소수가 아닐 때)
            flag = False
            break
        i += 1
    
    if flag:
        prime.append(n)
        ptr += 1
        counter += 1

for i in range(ptr):
    print(prime[i])

print(f"곱셈과 나눗셈을 실행한 횟수: {counter}")

