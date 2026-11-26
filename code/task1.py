def fun1(n):
    if n > 0:
        print(n)
        fun1(n - 1)

def fun2(n):
    if n > 0:
        for i in range(n):
            print(n)
        fun2(n - 1)

def fun3(n):
    if n > 0:
        i = 1
        while i < n:
            print(n)
            i = i * 2
        fun3(n - 1)

def fun4(n):
    if n > 0:
        print(n)
        fun4(n - 1)
        fun4(n - 1)
if __name__ == "__main__":
    print("Function 1, n = 4")
    fun1(4)
    print("Function 2, n = 4")
    fun2(4)
    print("Function 3, n = 4")
    fun3(4)
    print("Function 4, n = 3")
    fun4(3)
