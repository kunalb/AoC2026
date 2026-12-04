import Std.Data.HashSet

def main : IO Unit := do
  let grid ← (← IO.getStdin).readToEnd
  let mut trees : Std.HashSet (Int × Int) := ∅
  for (row, i) in grid.lines.toList.zipIdx do
    for (ch, j) in row.chars.toList.zipIdx do
      if ch == '#' then
        trees := trees.insert (i, j)

  IO.println trees.toList.toString
      
