# 입력받은 정수의 부호 (양수, 음수, 0) 출력하기

while(True):
    try: 
        number = int(input("정수를 입력하세요.: "))

        if number > 0:
            print("이 수는 양수입니다.")
        elif number < 0:
            print("이 수는 음수입니다.")
        else:
            print("이 수는 0입니다.")
                
    except Exception as e:
        print(e)