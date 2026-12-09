# class Solution:
#     def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
#         misses = 0
#         i=0
#         while students and misses < len(students):
#             if sandwiches[0] == students[0]:
#                 students.pop(0)
#                 sandwiches.pop(0)
#                 i+=1
#                 misses = 0
#             else:
#                 students.append(students.pop(0))
#                 misses+=1


#         return len(students)

class Solution:
    def countStudents(self, students, sandwiches):
        count = [0, 0]                 # count[0] = students wanting circular, count[1] = square
        for s in students:
            count[s] += 1

        for sandwich in sandwiches:    # go through the stack from the top down
            if count[sandwich] == 0:   # nobody left wants this one: everyone stuck
                break
            count[sandwich] -= 1       # someone who wants it eventually takes it

        return count[0] + count[1]     # students who never got a sandwich

        