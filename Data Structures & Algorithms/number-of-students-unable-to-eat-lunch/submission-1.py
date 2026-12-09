class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        misses = 0
        i=0
        while students and misses < len(students):
            if sandwiches[0] == students[0]:
                students.pop(0)
                sandwiches.pop(0)
                i+=1
                misses = 0
            else:
                students.append(students.pop(0))
                misses+=1


        return len(students)


        