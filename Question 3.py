def longest_un_word(file_name):
    fd = open(file_name, "r")
    longest = ""
    punctuation = ",.;:!?\"'()[]{}-*<>"

    for line in fd:
        for c in punctuation:
            line = line.replace(c, " ")
        words = line.split()

        for word in words:
            if word.startswith("un"):
                if len(word) > len(longest):
                    longest = word

    fd.close()
    return longest