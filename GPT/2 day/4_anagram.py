def anagranm(str_1:str,str_2:str):
    if len(str_1)!=len(str_2):
        return False
    
    dict_1,dict_2={},{}
    for index,ch_1 in enumerate(str_1):
        dict_1[ch_1]=dict_1.get(ch_1,0)+1
        ch_2=str_2[index]
        dict_2[ch_2]=dict_2.get(ch_2,0)+1
    
    return dict_1==dict_2

print(anagranm("listen", "silent"))
