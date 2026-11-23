import string
import sys

def get_words(text):
    words = [word.strip(string.punctuation).lower() for word in text.split()]
    words = [word for word in words if word]
    return words

def total_words(text):
    words = get_words(text)
    return len(words) , len(set(words))


def total_lines(text):
    lines  = text.splitlines()
    no_of_nonempty_lines= 0
    empty_lines = 0
    for line in lines:
        if line.strip():
            no_of_nonempty_lines +=1
        else:
            empty_lines +=1
    return (no_of_nonempty_lines + empty_lines) ,no_of_nonempty_lines

def words_count(text):
    dict2={}
    dict1={}
    words = get_words(text)
    for word in words:
        dict1[word] = dict1.get(word,0)+1
    sorted_dict = dict(sorted(dict1.items(), key = lambda item: (-item[1],item[0])))
    for key, val in list(sorted_dict.items())[:3]:
        dict2[key] = val
    return dict2

def read_text(path):
    with open(path, 'r') as file:
        return file.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python basics.py <file>")
        sys.exit(1)
    try:
        text = read_text(sys.argv[1])
    except FileNotFoundError:
        print(f"File not found: {sys.argv[1]}")
        sys.exit(1)

    total , unique = total_words(text)
    print(f"Total words:{total}, Unique words: {unique}")
    total_line, non_empty_line = total_lines(text)
    print(f"Total lines are :{total_line} ,Non-empty lines are: {non_empty_line}")
    top_three = words_count(text)
    print(f"Top three words are:",",".join(f"{w}={c}" for w,c in top_three.items()))


if __name__ == '__main__':
    main()
