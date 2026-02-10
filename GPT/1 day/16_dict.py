def count_string(text:str):
    set_text=set(text)
    print(set_text)
    result={}
    for key in set_text:
        result[key]=text.count(key)
    return result

text="Hello World. hi"
print(count_string(text))