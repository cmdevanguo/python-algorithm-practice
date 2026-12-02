class Student:
    def __init__(self, sid, academic, quality):
        self.sid = sid
        self.academic = academic
        self.quality = quality
        # 综合分数放大 10 倍保存，避免浮点误差：a*7 + b*3
        self.score10 = academic * 7 + quality * 3

    def total(self):
        return self.academic + self.quality

def is_excellent(stu):
    return stu.total() > 140 and stu.score10 >= 800

def main():
    n = int(input())
    res = []
    for _ in range(n):
        sid, a, b = map(int, input().split())
        stu = Student(sid, a, b)
        res.append("Excellent" if is_excellent(stu) else "Not excellent")
    print("\n".join(res))

main()