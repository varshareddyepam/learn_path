import threading

balance = 10000

lock = threading.Lock()

def withdraw(amount):
    global balance

    with lock:
        if balance >= amount:
            balance -= amount
            print("Withdrawn:", amount)
            print("Remaining balance:", balance)
        else:
            print("Insufficient balance")


t1 = threading.Thread(target=withdraw, args=(3000,))
t2 = threading.Thread(target=withdraw, args=(5000,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance:", balance)