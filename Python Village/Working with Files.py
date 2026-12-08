with open("", "r") as read_file: # PASTER YOUR PATH HERE!
  with open("./result.txt", "w+") as write_file:
    for index, line in enumerate(read_file.readlines()):
      if index % 2 == 1:
        if line:
          write_file.write(line)

    write_file.close()
  read_file.close()