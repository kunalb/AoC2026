import Std.Data.HashMap

def sortByFreq (l : Array Nat) : Array Nat := 
  l.foldl (fun acc x => acc.alter x (fun y => some (y.getD 0 + 1)))
          (∅ : Std.HashMap Nat Nat)
    |>.toArray
    |>.qsort (·.2 < ·.2)
    |>.map (·.1)

#guard sortByFreq #[1, 2, 1] == #[2, 1]

def main : IO Unit := do
  let lines ← (← IO.getStdin).lines
  let nums := sortByFreq (lines.filterMap (·.trimAscii.toNat?))

  IO.println (nums.drop (nums.size - 3)).prod
  IO.println (nums.take 3).prod
