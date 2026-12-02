from .solution import calculate, calculate2

input_s = """$ cd /
$ ls
dir a
14848514 b.txt
8504156 c.dat
dir d
$ cd a
$ ls
dir e
29116 f
2557 g
62596 h.lst
$ cd e
$ ls
584 i
$ cd ..
$ cd ..
$ cd d
4060174 j
8033020 d.log
5626152 d.ext
7214296 k"""


def test_calculate():
    assert calculate(input_s) == 95437

def test_calculate2():
    assert calculate2(input_s) == 24933642
