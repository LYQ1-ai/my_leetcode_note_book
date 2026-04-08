

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        key_indices = []
        for i, c in enumerate(s):
            if c in t:
                key_indices.append(i)

        if not key_indices:
            return ''

        diff_dict = {}
        for c in t:
            diff_dict[c] = diff_dict.get(c, 0) + 1

        min_start_index, min_end_index = 0, -1
        i,j = 0,0
        diff_dict[s[key_indices[j]]] -= 1
        while i <= j and j < len(key_indices):
            start_index, end_index = key_indices[i], key_indices[j]
            if any([count > 0 for count in diff_dict.values()]):
                j += 1
                if j == len(key_indices):
                    break
                end_index = key_indices[j]
                diff_dict[s[end_index]] -= 1
                continue

            if min_end_index < 0 or (min_end_index - min_start_index) > (end_index - start_index):
                min_start_index, min_end_index = start_index, end_index

            diff_dict[s[start_index]] += 1
            i += 1

        if min_end_index < 0:
            return ''

        return s[min_start_index: min_end_index + 1]


sol = Solution()
print(sol.minWindow("a", 'b'))
