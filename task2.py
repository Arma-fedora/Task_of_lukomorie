import os
import string
filename = input("ПУТЬ К ФАЙЛУ\n")
def get_words(file):
    with open(filename, encoding="utf-8") as file:
        words = file.read()
        words = words.lower()
        while '—' in words:
            words=words.replace('—','')
        while ';' in words:
            words = words.replace(';','')
        
        while '.' in words:
            words = words.replace('.','')

        while ',' in words:
            words = words.replace(',','')
        
        while '!' in words:
            words = words.replace('!','')
        words = words.split()
        return words
words1 = get_words(filename)
print(words1)
def get_words_dict(words2):
    top = dict()
    for _ in range(10):
        count = 0
        word = ''
        for i in words2:
            if count < words2.count(i):
                count = words2.count(i)
                word = i
        top[word] = count
        while word in words2:
            words2.remove(word)
    return top
topof10 = get_words_dict(words1)
with open(filename, 'r',encoding='utf-8') as file3:
    story = file3.read()
with open(filename, 'w',encoding='utf-8') as file4:
    file4.truncate(0)
with open(filename, 'w',encoding='utf-8') as file5:
    file5.writelines(story[::-1])
os.mkdir('new_folder')
with open("new_folder/result.txt",'w',encoding='utf-8') as file6:
    for i in topof10:
        file6.write(i+'\n')