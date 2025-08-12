# tests.py

import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


class TestGetFiles(unittest.TestCase):
    def test_dir(self):
        print(get_files_info("calculator", "."))

    def test_sub_dir(self):
        print(get_files_info("calculator", "pkg"))

    def test_out_of_scope(self):
        print(get_files_info("calculator", "/bin"))

    def test_traverse(self):
        print(get_files_info("calculator", "../"))


class TestGetContents(unittest.TestCase):
    # def test_long(self):
    #     print(get_file_content("calculator", "lorem.txt"))

    def test_sub_dir(self):
        print(get_file_content("calculator", "pkg/calculator.py"))

    def test_plain(self):
        print(get_file_content("calculator", "main.py"))

    def test_traverse(self):
        print(get_file_content("calculator", "/bin/cat"))


class TestWriteContents(unittest.TestCase):

    def test_sub_dir(self):
        print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

    def test_plain(self):
        print(
            write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        )

    def test_traverse(self):
        print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))


class TestRunPythonFile(unittest.TestCase):

    def test_tests(self):
        print("Running python files")
        print(run_python_file("calculator", "tests.py"))

    def test_plain(self):
        print(run_python_file("calculator", "main.py"))

    # Should error
    def test_traverse(self):
        print(run_python_file("calculator", "../main.py"))

    # Should error
    def test_nonexisting(self):
        print(run_python_file("calculator", "nonexistent.py"))


if __name__ == "__main__":
    unittest.main()
