def fun1(n):
    if n > 1:
        print(n)
        fun1(n // 2)

def fun2(n):
    if n > 1:
        for i in range(n):
            print(n)
        fun2(n // 2)

def fun3(n):
    if n > 1:
        for i in range(n):
            print(n)
        fun3(n // 2)
        fun3(n // 2)

if __name__ == "__main__":
    print("Function 1, n = 16")
    fun1(16)
    print("Function 2, n = 8")
    fun2(8)
    print("Function 3, n = 4")
    fun3(4)
