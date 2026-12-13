from collections import deque

class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        idx = 0
        unable_to_eat = 0

        while q and unable_to_eat < len(q):
            if q[0] == sandwiches[idx]:
                q.popleft()
                idx += 1
                unable_to_eat = 0
            else:
                q.append(q.popleft())
                unable_to_eat += 1
        return len(q)

        