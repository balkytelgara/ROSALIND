def gc_content(sequence: str) -> int:
  return (sequence.count("G") + sequence.count("C")) / len(sequence) * 100 if sequence else .0

def read_fasta(path: str) -> dict:
  records = {}
  label = None

  with open(path, "r") as file:
    for line in file:
      line = line.strip()

      if line.startswith(">"):
        label = line[1:]
        records[label] = ""
      else:
        records[label] += line

  return records

records = read_fasta("") # PASTE YOUR PATH HERE!
best_label = max(records, key=lambda k: gc_content(records[k]))

print(best_label)
print(f"{gc_content(records[best_label]):.6f}")