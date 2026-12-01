def read_students():
    """读取输入，返回学生列表 [(姓名, 语文, 数学, 英语), ...]"""
    n = int(input())
    students = []
    for _ in range(n):
        parts = input().split()
        name = parts[0]
        c, m, e = int(parts[1]), int(parts[2]), int(parts[3])
        students.append((name, c, m, e))
    return students

def is_rival(a, b):
    """判断两名学生是否为"旗鼓相当的对手"""
    # 每科分差都不大于 5
    for k in range(1, 4):
        if abs(a[k] - b[k]) > 5:
            return False
    # 总分分差不大于 10
    total_a = a[1] + a[2] + a[3]
    total_b = b[1] + b[2] + b[3]
    return abs(total_a - total_b) <= 10

def find_rivals(students):
    """找出所有对手组合，按字典序返回"""
    result = []
    n = len(students)
    for i in range(n):
        for j in range(i + 1, n):
            if is_rival(students[i], students[j]):
                result.append(students[i][0] + " " + students[j][0])
    return result

def main():
    students = read_students()
    rivals = find_rivals(students)
    if rivals:
        print("\n".join(rivals))

main()