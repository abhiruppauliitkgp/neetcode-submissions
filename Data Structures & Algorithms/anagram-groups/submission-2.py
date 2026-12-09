class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = defaultdict(list)

        for s in strs:
            ok = ''.join(sorted(s))
            store[ok].append(s)


        return list(store.values())    
