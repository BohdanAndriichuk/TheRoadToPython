def consis_str(text:str):
    max_len=0
    temp=""
    for i in range(len(text)):
        if text[i] in temp:
            temp=temp[temp.index(text[i])+1:]
        temp+=text[i]
        max_len=max(len(temp),max_len)
    return max_len
print(consis_str("abcabcdbb"))