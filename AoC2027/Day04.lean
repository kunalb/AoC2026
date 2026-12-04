def solve (barcode : String) : Except String Nat := do
  for sz in 1...=barcode.length do
    if ms sz then
      return sz
  throw barcode
  where ms (sz : Nat) : Bool := Id.run do
      let mut pat := (barcode.take sz).chars.toArray
      let mut i := 0
      for ch in (barcode.drop sz).chars do
        match pat[i]!, ch with
        | _, '?' => pure ()
        | '?', _ => pat := pat.set! i ch
        | p, c => if p != c then return false
        i := (i + 1) % sz
      return true


def main : IO Unit := do
  let lines ← (← IO.getStdin).lines
  IO.println (← IO.ofExcept (lines.mapM solve)).sum
  IO.println (← IO.ofExcept (solve (String.join lines.toList)))




