
import time, os
from pprint import pprint

DIR_TO_SCAN = 'C:\\Users\\nelal\\OneDrive\\Pulpit\\python kurs'

EXT_TO_LANG ={
    ".c": "C/C++",
    ".cc": "C/C++",
    ".h": "C/C++",
    ".hpp": "C/C++",
    ".cpp": "C/C++",
    ".ino": "C/C++",
    ".py": "Python",
    ".pyw": "Python",
    ".html": "HTML",
    ".htm": "HTML",
    ".css": "CSS",
    ".js": "JavaScript",
    ".bat": "Batch",
    ".pl": "Perl",
    ".php": "PHP",
}  

def count_lines(fname):
    with open(fname, "rb") as f:
        return len(f.readlines())


def get_stats(stats):
    #unknown_ext = set()
    langs = {}
    total_loc = 0
    for path, dirs, files in os.walk(DIR_TO_SCAN):
        path_el = path.split(os.path.sep)
        if any([x.startswith(".") for x in path_el]):
            continue
        for file in files:
            full_fname = f"{path}\{file}"
            _, ext = os.path.splitext(file)
            ext = ext.lower()
            lang = EXT_TO_LANG.get(ext)
            if lang is None:
                #unknown_ext.add(ext)
                continue
            loc = count_lines(full_fname)    
            total_loc += loc
            if lang in langs:
                langs[lang] += loc
            else: 
                langs[lang] = loc

    #print(unknown_ext)
    stats["langs"] = langs
    stats["totalLoC"] = total_loc



def show_stats(stats):
   # pprint(stats)
   print("\x1b[2J", end = " ")
   show_stats_for("Python", stats['langs'].get("Python", 0))
   show_stats_for("HTML", stats['langs'].get("HTML", 0))
   show_stats_for("C/C++", stats['langs'].get("C/C++", 0))

def show_stats_for(label,loc):
    i =1
    BAR_WIDTH = 40
    while i < loc:
        i *= 2
    bar_size = int((loc/i) *BAR_WIDTH)
    bar = bar_size*'#'
    print(f"\x1b[1;37m{label}\x1b[1;37")
    print(f" \x1b[1;31m{loc:5} \x1b[1;31 \x1b[1;32m{bar}\x1b[1;32")
    print()

def main():
    stats_in_time = []
    stats = {
        "totalLoC": None,
        "langs":{
            # Python
        }
    }
    try:
        while True:
            get_stats(stats)
            show_stats(stats)
            time.sleep(10) #seconds
    except KeyboardInterrupt:
        pass




if __name__ == "__main__":
    main()