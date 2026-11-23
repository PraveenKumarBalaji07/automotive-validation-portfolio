def first_unique(list1):
    dict1={}
    for item in list1:
        dict1[item] = dict1.get(item, 0 ) + 1

    for key,val in dict1.items():
        if val == 1:
            return key
    return None


def main():
    list1 = ["0x100", "0x200", "0x300", "0x200", "0x100"]
    unique_item = first_unique(list1)
    print("Unique item = ",unique_item)


if __name__ == "__main__":
    main()