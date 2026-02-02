# 1000 이하의 소수를 나열하기

counter = 0 # 나눗셈 횟수 카운트

x = 1000
flag = False
for n in range(2, x + 1):
    flag = True
    i = 2
    while i < n:
        counter += 1
        if n % i == 0: # 한번이라도 나누어 떨어지면 (소수가 아니면)
            flag = False
            break
        i += 1
    if flag:
        print(n)
    
print(f"나눗셈을 실행한 횟수: {counter}")