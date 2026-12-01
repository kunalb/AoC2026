
def part1 (_input : String) : Nat := String.length _input



def main : IO Unit := do
  let input <- IO.getStdin
  let line <- stdin.getLine
  IO.println s!"{part1 input }"
