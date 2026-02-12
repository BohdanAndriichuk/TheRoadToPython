def max_len_substr(s:str):
    substr=set()
    left=right=0

    for right,ch in enumerate(s):
        while ch in substr and left<right:
            substr.remove(ch)
            left+=1

        substr.add(ch)
        max_len=max(len(substr),right-left+1)
    return max_len

print(max_len_substr("abcabcdbb"))