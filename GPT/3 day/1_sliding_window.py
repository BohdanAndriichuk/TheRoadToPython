def max_len_substr(s:str):
    substr=set()
    left=0
    max_len=0

    for right,ch in enumerate(s):
        while ch in substr:
            substr.remove(s[left])
            left+=1

        substr.add(ch)
        max_len=max(max_len,right-left+1)
        print(substr)
    return max_len

print(max_len_substr("abcabcdbb"))