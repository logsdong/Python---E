import sys


def cat_file(filename: str):
    # Open thefile
    file = open(filename, "r")

    # print thefile
    contentOfTheFile = file.read()
    print(contentOfTheFile)

    # Close
    file.close()


if __name__ == "__main__":
    # sys.argv is a list of strings that will contain the parameters passed to the program.
    # The first entry in the list is always the name of the program.

    # Things to answer/explore:

    # 1. Implement extracting a single parameter from sys.argv and running cat_file on it.

    # 2. Consider also that the program can be run with no additional parameters.

    # 3  How can you call cat_file on each of the command line parameters except the name of the
    #    program (first parameter)?

    # 4. What should happen if the arguments given don't exist?

    # 5. If multiple files are passed as parameters to the program and one does not exist what
    #    should happen? Should the program exit ungracefully and dump a stack trace? Should the
    #    program exit with a meaningful error? Should the program still try and print the other
    #    given files?
    #
    #    Note: There a multiple correct answers to this, and each depends on the philosophy of the
    #          developer and the use cases for the program. Each would be good to explore to
    #          understand IMO.

    cat_file('theTextFile.txt')
