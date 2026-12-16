# Problem: 1700. Number of Students Unable to Eat Lunch
# Link: https://leetcode.com/problems/number-of-students-unable-to-eat-lunch/
# Difficulty: Easy
# Language: Python3
# Submission: https://leetcode.com/submissions/detail/1394553181/

class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        length = len(students) # Sandwiches will be the same length
        student_queue = deque(students)
        sandwich_stack = sandwiches[::-1]

        last_served = 0
        while len(student_queue) > 0 and last_served < len(student_queue):
            if sandwich_stack[-1] == student_queue[0]:
                sandwich_stack.pop()
                student_queue.popleft()
                last_served = 0
            else:
                student_queue.append(student_queue.popleft())
                last_served += 1

        return len(student_queue)
