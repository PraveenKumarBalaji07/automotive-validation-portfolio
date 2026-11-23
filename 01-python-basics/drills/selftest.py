def count_by_channel(dict_ch):
    dict1 = {}
    for x in dict_ch:
        a,b = x.split(":")
        dict1[a] = dict1.get(a,0)+1
    return dict1


def ids_above(ids_hex, threshold):
    """ids_hex: hex strings without 0x, e.g. "7FF".
    Return the UNIQUE IDs strictly greater than threshold,
    sorted ascending, formatted like '0x7FF'."""
    unique_ids = set()
    for val in ids_hex:
        n = int(val,16)
        if n > threshold:
            unique_ids.add(n)
    unique_id = sorted(list(unique_ids))
    unique_id = [f"0x{x:X}" for x in unique_id]

    return unique_id

def min_max_gap(timestamps):
    """Sorted timestamps in seconds. Return (min_gap_ms, max_gap_ms),
    each rounded to 1 decimal. Fewer than 2 timestamps -> None."""
    time_list=[]
    if len(timestamps) < 2:
        return None
    for i in range(len(timestamps)-1):
        time_diff = timestamps[i] - timestamps [i+1]
        time_list.append(round(1000*(-1*time_diff if time_diff < 0 else time_diff),2))
    time_list.sort()
    min_gap = time_list[0]
    max_gap = time_list[-1]
    return ([min_gap,max_gap])




def main():
    dict1 = count_by_channel(["1:100", "2:200", "1:300", "1:100", "2:7FF"])
    print(dict1)
    list_1 = (ids_above(["7FF", "100", "200", "100", "18FEF100", "150"], 0x150))  # ['0x200', '0x7FF', '0x18FEF100']
    list_2 = (ids_above(["200"], 0x200))
    print(list_1 , list_2)
    min_max_list = (min_max_gap([0.0, 0.1, 0.35, 0.4]))  # (50.0, 250.0)
    print(min_max_list)
    min_max_list = (min_max_gap([0.5]))  # None
    print(min_max_list)
    min_max_list = (min_max_gap([]))  # None
    print(min_max_list)

if __name__ == "__main__" :
    main()
