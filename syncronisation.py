import threading

lock = threading.Lock()

def display():
    lock.acquire()
    for i in range(1, 6):
        print(i)
    lock.release()

t1 = threading.Thread(target=display)
t2 = threading.Thread(target=display)

t1.start()
t2.start()

t1.join()
t2.join()