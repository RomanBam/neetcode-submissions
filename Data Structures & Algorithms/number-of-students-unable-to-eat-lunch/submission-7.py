class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        res = len(students)
        cnt = Counter(sandwiches)

        for s in sandwiches:
            if cnt[s] > 0:
                res -= 1
                cnt -= 1
            else:
                return res
            return res