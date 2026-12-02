import Std.Data.HashMap

def order := "roygbv"
def lookup := order.toList.zipIdx |> Std.HashMap.ofList
def len := order.length

def part1 (program : String) : Int32 :=
  let addLen (x : Int32) := if x <= 0 then x + len.toInt32 else x

  program.foldl
    (fun (pt, dist) ch => (ch, dist + addLen (lookup[ch]!.toInt32 - lookup[pt]!.toInt32)))
    ('r', 0)
    |>.2

def part2 (program: String) : Nat :=
  let counts := program.foldl 
    (fun m ch => m.alter ch (fun x => some (x.getD 0 + 1)))
    (∅ : Std.HashMap Char Nat)

  let safeDist a b := 
    let idxA := dbgTraceVal lookup[dbgTraceVal a]!
    let idxB := dbgTraceVal lookup[dbgTraceVal b]!
    if idxA <= idxB then len + idxA - idxB else idxA - idxB

  (order.drop 1).revChars.toList.filter (counts.contains ·) 
    |>.foldl
    (fun (pt, dist) ct => (ct, dist + dbgTraceVal (safeDist ct pt) + len * (counts[ct]?.getD 0 - 1)))
    ('r', 6 * counts['r']?.getD 0)
    |>.2

def main : IO Unit := do
  let line ← (← IO.getStdin).readToEnd 
  let program := line.trimAscii.toString
  IO.println (part1 program)
  IO.println (part2 program)



