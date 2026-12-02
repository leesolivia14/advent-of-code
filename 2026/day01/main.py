# import the text file
# go through all nums
# keep track of counter of the nums
# find top 3 frequent
# multiply

import heapq

def create_dictionary(file_path):
    d = {}
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            cleaned_line = line.strip()
            if cleaned_line in d.keys():
                d[cleaned_line] += 1
            else:
                d[cleaned_line] = 1
    return d


def find_product(id_list):
    res = 1
    for t in id_list:
        res *= int(t)
    return res


def find_top_3_frequent_ids(d):
    return heapq.nlargest(3, d, key=d.get)

def find_top_3_infrequent_ids(d):
    return heapq.nsmallest(3, d, key=d.get)



if __name__ == "__main__":
    file_path = "input.txt"
    d = create_dictionary(file_path=file_path)

    top_3_frequent_ids = find_top_3_frequent_ids(d=d)
    top_3_infrequent_ids = find_top_3_infrequent_ids(d=d)

    product_of_top_3_frequent_ids = find_product(top_3_frequent_ids)
    product_of_top_3_infrequent_ids = find_product(top_3_infrequent_ids)

    print("product_of_top_3_frequent_ids: ", str(product_of_top_3_frequent_ids))
    print("product_of_top_3_infrequent_ids: ", str(product_of_top_3_infrequent_ids))



