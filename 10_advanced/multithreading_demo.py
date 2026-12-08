import threading
import time

def function1(my_range):
    for i in range(my_range):
        print(f"Printing {i + 1} from function 1.")
        time.sleep(1)

def function2(my_range):
    for i in range(my_range):
        print(f"Printing {i + 1} from function 2.")
        time.sleep(2)

def function3(my_range):
    for i in range(my_range):
        print(f"Printing {i + 1} from function 3.")
        time.sleep(3)


thread1 = threading.Thread(target=function1, args=[100])
thread2 = threading.Thread(target=function2, args=[100])
thread3 = threading.Thread(target=function3, args=[100])


thread1.start()
thread2.start()
thread3.start()
