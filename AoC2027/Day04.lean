def solve (barcode : String) : Except String Nat := 
  let ms (sz : Nat) : Option Nat :=
    Id.run do
      let mut pat := (barcode.take sz).copy.chars.toArray
      let mut i := 0
      for ch in barcode do
        if ch == '?' && pat[i]! == '?' then
          pure ()
        else if pat[i]! == '?' then
          pat := pat.set! i ch
        else if ch == '?' then
          pure ()
        else if pat[i]! != ch then
          return none

        i := (i + 1) % sz

      return some sz

  match ((1...=barcode.length).toList.findSome? ms) with
  | some val => .ok val
  | none => .error barcode


def main : IO Unit := do
  let lines ← (← IO.getStdin).lines
  IO.println (← IO.ofExcept (lines.mapM solve)).sum
  IO.println (← IO.ofExcept (solve (String.join lines.toList)))




