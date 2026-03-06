
def cat_file(theFile):
    # Open thefile
    File = open(theFile, "r")

    # print thefile
    contentOfTheFile = File.read()
    print(contentOfTheFile)

    # Close
    File.close()

cat_file('theTextFile.txt')
