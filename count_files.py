import os
import sys
from tabulate import tabulate

def main():
    directory = '.'
    if len(sys.argv) == 2:
        directory = sys.argv[1]
        
    file_count, str_list = folder_count(directory)
    print(f'\nTotal Number of Files: {file_count}\n')
    # Prepare table data
    table = [(name, count) for name, count in str_list]
    headers = ["Folder", "File Count (Shallow)"]
    print(tabulate(table, headers=headers, tablefmt="grid"))

def folder_count(folder_dir):
    deep_c = 0
    local_c = 0
    folder_tuple_list = []
    for f in os.listdir(folder_dir):
        path = os.path.join(folder_dir, f)
        if os.path.isfile(path):
            local_c += 1
            continue
        if os.path.isdir(path):
            sub_deep_c, sub_folder_list = folder_count(path)
            deep_c += sub_deep_c
            folder_tuple_list.extend(sub_folder_list)
    deep_c += local_c
    folder_tuple_list.append((folder_dir, local_c))
    return (deep_c, folder_tuple_list)

if __name__ == "__main__":
    main()