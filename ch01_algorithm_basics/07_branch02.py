# 4개로 분기하는 조건문

while(True):
    try:
        number = int(input("정수를 입력하세요.: "))

        if number == 1:
            print("A")
        elif number == 2:
            print("B")
        elif number == 3:
            print("C")
        # else:
        #   pass
        
    except Exception as e:
        print(e)