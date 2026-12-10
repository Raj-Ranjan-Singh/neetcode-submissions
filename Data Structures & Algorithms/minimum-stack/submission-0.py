class MinStack:

    def __init__(self):
        # self.min = float('inf')
        self.stack = []
        self.idx_min = []

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(val)
            self.idx_min.append(val)
        else:
            last_min = self.idx_min[-1]
            if val<last_min:
                self.idx_min.append(val)
            else:
                self.idx_min.append(last_min)
            self.stack.append(val)

    def pop(self) -> None:
        if not self.stack:
            return
        self.idx_min.pop()
        return self.stack.pop()

    def top(self) -> int:
        if not self.stack:
            return
        return self.stack[-1]

    def getMin(self) -> int:
        if not self.idx_min:
            return
        return self.idx_min[-1]
