Task 1: Decreasing Functions

Master Theorem

Form of the recurrence:

T(n) = a·T(n - b) + f(n)


- a: number of recursive calls;
- b: amount by which the problem size decreases;
- f(n): work done outside the recursive calls

Cases:

```
Case 1:  a < 1 => T(n) = O(f(n)) = O(n^k)
Case 2:  a = 1 => T(n) = O(n · f(n))= O(n^(k+1))
Case 3:  a > 1 => T(n) = O(a^(n/b)·f(n))= O(n^k · a^(n/b))
```

How to choose: a = 1 means case 2, a > 1 means case 3, a < 1 means case 1.

Function 1: T(n) = T(n - 1) + 1

```java
void fun(int n) {
    if (n > 0) {
        System.out.println(n);
        fun(n - 1);
    }
}
```

println(n) is called once: f(n) = 1.
fun(n - 1) is called once: a = 1, b = 1.
T(n) = T(n-1) + 1.

a = 1, b = 1, f(n) = 1.

```
T(n) = T(n-1) + 1
     = T(n-2) + 2
     = T(n-3) + 3
     ...
     = T(n-k) + k
```

n - k = 0, so k = n:

T(n) = T(0) + n = 1 + n

T(n) = n + 1 => O(n).

Recursion depth: n

Recursion tree:

images/task1_f1_tree.png

a = 1 => case 2. f(n) = 1, k = 0 T(n) = O(n · 1) = O(n).

```
Comparison: by hand => n + 1 = O(n)
the theorem => O(n)
Same answer
```

Function 2: T(n) = T(n - 1) + n

```java
void fun(int n) {
    if (n > 0) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n - 1);
    }
}
```

loop runs n times: f(n) = n.
fun(n - 1) is called once: a = 1, b = 1.
T(n) = T(n-1) + n.

a = 1, b = 1, f(n) = n.

```
T(n) = T(n-1) + n
     = T(n-2) + (n-1) + n
     = T(n-3) + (n-2) + (n-1) + n
     ...
     = T(n-k) + (n-k+1) + ... + (n-1) + n
```

When k = n:

```
T(n) = T(0) + 1 + 2 + 3 + ... + n
     = 1 + n(n+1)/2
```

n(n+1)/2 = (n² + n)/2. T(n) = O(n²).

Recursion depth: n

Recursion tree:

images/task1_f2_tree.png

The tree is a line again, but now each level does different work: n, n-1, n-2, ..., 1. When we add all levels we get the sum 1 + 2 + ... + n.

Master Theorem: a = 1 => case 2. f(n) = n, k = 1. T(n) = O(n · n) = O(n²).

```
Comparison: by hand n(n+1)/2 + 1 = O(n²)
theorem O(n²)
Same answer.
```

Function 3: T(n) = T(n - 1) + log n

```java
void fun(int n) {
    if (n > 0) {
        for (int i = 1; i < n; i = i * 2) {
            System.out.println(n);
        }
        fun(n - 1);
    }
}
```

i = 1, 2, 4, 8, ... i >= n, loop runs log n times: f(n) = log n.
fun(n - 1) is called once: a = 1, b = 1.
T(n) = T(n-1) + log n.

a = 1, b = 1, f(n) = log n.

```
T(n) = T(n-1) + log n
     = T(n-2) + log(n-1) + log n
     ...
     = T(0) + log 1 + log 2 + ... + log n
     = 1 + log(1 · 2 · 3 · ... · n)
     = 1 + log(n!)
```

```
Each log i <= log n => sum <= nlogn 
So T(n) = Θ(n log n).
```

Recursion depth: n.

Recursion tree:

images/task1_f3_tree.png

Master Theorem: a = 1, => case 2. T(n) = O(n · f(n)) = O(n log n).

```
Comparison: by hand 1 + log(n!) = Θ(n log n)
theorem O(n log n).
Same answer.
```

Function 4: T(n) = 2T(n - 1) + 1

```java
void fun(int n) {
    if (n > 0) {
        System.out.println(n);
        fun(n - 1);
        fun(n - 1);
    }
}
```

println(n) runs once: f(n) = 1.
fun(n - 1) called two times: a = 2, b = 1.
T(n) = 2T(n-1) + 1.

a = 2, b = 1, f(n) = 1.

```
T(n) = 2T(n-1) + 1
     = 2[2T(n-2) + 1] + 1         = 4T(n-2) + 2 + 1
     = 4[2T(n-3) + 1] + 2 + 1     = 8T(n-3) + 4 + 2 + 1
     ...
     = 2^k · T(n-k) + 2^(k-1) + ... + 2 + 1
     = 2^k · T(n-k) + 2^k - 1
```

Stop when k = n:

T(n) = 2^n · T(0) + 2^n - 1 = 2^n + 2^n - 1 = 2^(n+1) - 1

T(n) = O(2ⁿ).

Recursion depth: n

Recursion tree:

images/task1_f4_tree.png

Total = 1 + 2 + 4 + ... + 2ⁿ = 2ⁿ⁺¹ - 1.

Master Theorem: a = 2 > 1 => case 3. b = 1, f(n) = 1, k = 0. T(n) = O(n^0 · 2^(n/1)) = O(2ⁿ).

```
Comparison: by hand 2ⁿ⁺¹ - 1 = O(2^n)
theorem O(2^n).
Same answer.
```

Comparison of the four decreasing functions

All four functions have the same depth.

Functions 1, 2, 3 have one recursive call (a = 1). All of their trees are a line, so the bigger the loop inside the bigger the complexity.

Function 4 calls itself two times, so the number of calls doubles each level. It is the slowest function of the 4.

Functions in order(speed): Function 1 O(n)-> Function 3 O(n log n)-> Function 2 O(n²)-> Function 4 O(2ⁿ)

Task 2: Dividing Functions

Master Theorem for Dividing Functions

Form of the recurrence:


T(n) = aT(n/b) + f(n)


- a: number of subproblems
- b: by how much the input is divided
- f(n): work done outside the recursive calls


```
Case 1:  log_b(a)>k->T(n)=Θ(n^(log_b a))
Case 2:  log_b(a)=k
         p>-1->T(n)=Θ(n^k*log^(p+1)n)
         p=-1->T(n)=Θ(n^k*loglogn)
         p<-1->T(n)=Θ(n^k)
Case 3:  log_b(a) < k
         p>= 0->T(n)=Θ(n^k*log^pn)
         p<0->T(n)=Θ(n^k)
```

Function 1: T(n) = T(n/2) + 1

```java
void fun(int n) {
    if (n > 1) {
        System.out.println(n);
        fun(n / 2);
    }
}
```

println(n) runs once: f(n) = 1.
fun(n / 2) called once: a = 1, b = 2.
T(n) = T(n/2) + 1.

a = 1, b = 2, f(n) = 1.

Recursion tree:

images/task2_f1_tree.png

Height of the tree: n/2^h = 1 => h = log2n.

```
T(n) = T(n/2) + 1
     = T(n/4) + 2
     = T(n/8) + 3
     ...
     = T(n/2^k) + k
n/2^k = 1 -> k = log n
T(n) = T(1) + log n = 1 + log n
T(n) = O(log n).
```

```
Master Theorem: log₂(1) = 0. f(n) = 1 = n^0 · log^0n, so k = 0, p = 0. log_b(a) = k => case 2 with p = 0 > -1.
T(n) = Θ(n^0 · log^1 n) = Θ(log n).
```

```
Comparison: 1 + log n
the theorem Θ(log n)
Same answer.
```

Function 2: T(n) = T(n/2) + n

```java
void fun(int n) {
    if (n > 1) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n / 2);
    }
}
```

loop runs n times: f(n) = n.
fun(n / 2) called once: a = 1, b = 2.
T(n) = T(n/2) + n.

a = 1, b = 2, f(n) = n.

Recursion tree:
images/task2_f2_tree.png

Height of the tree: log2 n.

Total work:

```
T(n) = n + n/2 + n/4 + ... + 2 + T(1)
     = n · (1 + 1/2 + 1/4 + ...)
```

```
T(n) < 2n + 1. loops print 2n - 2 times.
T(n) = O(n).
```

```
Master Theorem: log₂(1)=0. f(n)=n, so k=1, p=0. log_b(a)=0 < 1 = k => case 3 with p = 0.
T(n) = Θ(n^1 · log^0 n) = Θ(n).
```

```
Comparison: tree gives less than 2n
theorem gives Θ(n)
Same answer
```

Function 3: T(n) = 2T(n/2) + n

```java
void fun(int n) {
    if (n > 1) {
        for (int i = 0; i < n; i++) {
            System.out.println(n);
        }
        fun(n / 2);
        fun(n / 2);
    }
}
```


loop runs n times: f(n) = n.
fun(n / 2) is called two times: a = 2, b = 2.
T(n) = 2T(n/2) + n.

a = 2, b = 2, f(n) = n.

Recursion tree:

images/task2_f3_tree.png

Height of the tree: n/2^h = 1 => h = log2 n.

Total work:

```
T(n) = n + n + ... + n (log n times) + n
     = n log n + n
```

T(n) = O(n log n).

```
Master Theorem: log2(2) = 1. f(n) = n, so k = 1, p = 0.
log_b(a) = k => case 2 with p = 0 > -1.
T(n) = Θ(n^1 · log^1 n) = Θ(n log n).
```

```
Comparison: tree gives n log n + n
theorem gives Θ(n log n)
Same answer
```

Checking the results with code

I wrote two files task1.py and task2.py to get the amount of print(n)'s and to see for myself how these function work. 

References

Recurrence pdf file in ocs(Document 9)
https://habr.com/ru/articles/782608/