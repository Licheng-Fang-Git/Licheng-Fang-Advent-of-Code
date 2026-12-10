def is_palindrome(q):
    if len(q) <= 1:
        return True
    s = ArrayStack()
    middle_idx = len(q) // 2
    for _ in range(middle_idx):
        s.push(q.dequeue())
    equal = True
    if len(q) % 2 != 0:
        q.enqueue(q.dequeue())
    m = len(q)
    n = len(s)
    for _ in range(n):
        val1 = q.dequeue()
        val2 = s.pop()
        if val1 != val2:
            equal = False
        s.push(val1)
        q.enqueue(val2)
    for _ in range(n):
        q.enqueue(s.pop())
    for _ in range(m):
        q.enqueue(q.dequeue())
    return equal