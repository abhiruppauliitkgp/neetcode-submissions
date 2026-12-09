
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        nexthigh = []
        store = []

        for i in range(len(temperatures)-1, -1, -1):

            while(store != [] and temperatures[store[-1]] <= temperatures[i]):
                store.pop()

            if(store == []):
                nexthigh.append(0)
            else:
                nexthigh.append(store[-1] - i)

            store.append(i)

        return nexthigh[::-1]
