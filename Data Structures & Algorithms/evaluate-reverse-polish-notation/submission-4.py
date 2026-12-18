class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = { '+': lambda x,y: x+y,
                '-': lambda x,y: x-y,
                '*': lambda x,y: x*y,
                '/': lambda x,y: int(x/y)
                }

        nums = []

        for t in tokens:
            if t in ops:
                a = nums.pop()
                b = nums.pop()

                res = ops[t](b,a)
                nums.append(res)

            else:
                nums.append(int(t))

        return nums[0]