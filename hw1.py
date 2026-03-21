# 1
a = -1.6
b = 2.99
print(int(a), int(b))

# 2

url = 'www.my_site.com#about'
url = url.replace('#', '/')
print(url)

# 3

def add_ing(word): 
    return word + 'ing'

print(add_ing('stroka'))

# 4
def change_words(string: str):
    words = string.split()
    return ' '.join(words[::-1])

print(change_words('Ivan Ivanov'))

# 5
def delete_place(string: str): 
    return string.strip()

print(delete_place('         qq                  '))

6


# 7
list = [1, 2, 3, 4, 5]
print(list[1])

# 8
a = 'employ'
b = 'employment'
print(a in b)

# 9

# 10
a = [1, 5, 2, 9, 2, 9, 1]
def unique(arr: list):
    result = []
    for i in arr: 
        if arr.count(i) == 1: 
            result.append(i)
    return result

print(unique(a))